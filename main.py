from fastapi import FastAPI, Depends, HTTPException, BackgroundTasks, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session
from typing import List, Dict
from datetime import datetime
import json
import asyncio

from database import init_db, get_db
from schemas import NovelCreate, NovelResponse, SearchRequest, SearchStatusResponse
from scraper_manager import get_scraper_manager
from database import Novel, SearchHistory

app = FastAPI(title="言情小说搜索API", version="1.0.0")

# CORS 设置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应该限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 启动时初始化数据库
@app.on_event("startup")
async def startup_event():
    init_db()
    print("数据库初始化完成")

# WebSocket 连接管理
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                pass

manager = ConnectionManager()

@app.get("/")
async def root():
    return {
        "message": "言情小说搜索API",
        "version": "1.0.0",
        "endpoints": {
            "search": "/api/search",
            "status": "/api/status/{search_id}",
            "ws": "/ws/{search_id}"
        }
    }

@app.post("/api/search", response_model=Dict)
async def search_novels(
    request: SearchRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """搜索言情小说"""
    try:
        # 1. 检查缓存
        if request.use_cache:
            cached_results = _search_in_cache(db, request.query, request.query_type)
            if cached_results:
                return {
                    "status": "completed",
                    "message": "从缓存获取结果",
                    "search_id": 0,
                    "results": cached_results,
                    "count": len(cached_results)
                }

        # 2. 创建搜索记录
        search_history = SearchHistory(
            query=request.query,
            query_type=request.query_type,
            status="searching",
            platforms=json.dumps(request.platforms)
        )
        db.add(search_history)
        db.commit()
        db.refresh(search_history)

        # 3. 异步执行爬虫搜索
        background_tasks.add_task(
            _perform_background_search,
            search_history.id,
            request.query,
            request.query_type,
            request.platforms,
            db
        )

        return {
            "status": "searching",
            "message": "搜索已开始，请通过WebSocket或状态接口获取结果",
            "search_id": search_history.id,
            "results": [],
            "count": 0
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"搜索失败: {str(e)}")

@app.get("/api/status/{search_id}", response_model=SearchStatusResponse)
async def get_search_status(search_id: int, db: Session = Depends(get_db)):
    """获取搜索状态"""
    search_history = db.query(SearchHistory).filter(SearchHistory.id == search_id).first()

    if not search_history:
        raise HTTPException(status_code=404, detail="搜索记录不存在")

    # 获取结果
    novels = db.query(Novel).filter(
        Novel.title.contains(search_history.query) |
        Novel.keywords.contains(search_history.query)
    ).all()

    return SearchStatusResponse(
        id=search_history.id,
        status=search_history.status,
        query=search_history.query,
        results_count=search_history.results_count,
        platforms=json.loads(search_history.platforms) if search_history.platforms else [],
        created_at=search_history.created_at,
        completed_at=search_history.completed_at,
        results=[NovelResponse.from_orm(novel) for novel in novels]
    )

@app.get("/api/novels/{novel_id}", response_model=NovelResponse)
async def get_novel(novel_id: int, db: Session = Depends(get_db)):
    """获取单个小说详情"""
    novel = db.query(Novel).filter(Novel.id == novel_id).first()

    if not novel:
        raise HTTPException(status_code=404, detail="小说不存在")

    # 增加搜索计数
    novel.search_count += 1
    db.commit()

    return NovelResponse.from_orm(novel)

@app.get("/api/popular")
async def get_popular_novels(db: Session = Depends(get_db), limit: int = 10):
    """获取热门小说"""
    novels = db.query(Novel).order_by(
        Novel.search_count.desc(),
        Novel.search_score.desc()
    ).limit(limit).all()

    return {
        "results": [NovelResponse.from_orm(novel) for novel in novels],
        "count": len(novels)
    }

@app.websocket("/ws/{search_id}")
async def websocket_search_status(websocket: WebSocket, search_id: int):
    """WebSocket 实时搜索状态更新"""
    await manager.connect(websocket)
    try:
        db = next(get_db())

        while True:
            # 检查搜索状态
            search_history = db.query(SearchHistory).filter(SearchHistory.id == search_id).first()

            if not search_history:
                await websocket.send_json({"error": "搜索记录不存在"})
                break

            # 发送当前状态
            novels = db.query(Novel).filter(
                Novel.title.contains(search_history.query) |
                Novel.keywords.contains(search_history.query)
            ).all()

            status_data = {
                "search_id": search_history.id,
                "status": search_history.status,
                "results_count": search_history.results_count,
                "results": [NovelResponse.from_orm(novel).dict() for novel in novels]
            }

            await websocket.send_json(status_data)

            # 如果搜索完成，退出循环
            if search_history.status == "completed":
                break

            # 等待2秒后再次检查
            await asyncio.sleep(2)

    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        await websocket.send_json({"error": str(e)})
        manager.disconnect(websocket)

def _search_in_cache(db: Session, query: str, query_type: str) -> List[Dict]:
    """从缓存中搜索结果"""
    try:
        # 根据查询类型构建搜索条件
        if query_type == "author":
            novels = db.query(Novel).filter(Novel.author.contains(query)).all()
        elif query_type == "plot":
            novels = db.query(Novel).filter(Novel.plot_summary.contains(query)).all()
        else:  # keyword
            novels = db.query(Novel).filter(
                Novel.title.contains(query) |
                Novel.keywords.contains(query) |
                Novel.plot_summary.contains(query)
            ).all()

        if novels:
            return [NovelResponse.from_orm(novel).dict() for novel in novels]
        return []

    except Exception as e:
        print(f"缓存搜索错误: {e}")
        return []

async def _perform_background_search(search_id: int, query: str, query_type: str, platforms: List[str], db: Session):
    """后台执行搜索任务"""
    try:
        # 更新状态为搜索中
        search_history = db.query(SearchHistory).filter(SearchHistory.id == search_id).first()
        search_history.status = "searching"
        db.commit()

        # 执行爬虫搜索
        scraper_manager = get_scraper_manager()
        results = await scraper_manager.search_all_platforms(query, query_type, platforms)

        # 保存结果到数据库
        saved_count = 0
        for result in results:
            try:
                # 检查是否已存在
                existing_novel = db.query(Novel).filter(
                    Novel.title == result['title'],
                    Novel.platform == result['platform']
                ).first()

                if not existing_novel:
                    novel = Novel(
                        title=result['title'],
                        author=result.get('author', '未知作者'),
                        platform=result['platform'],
                        plot_summary=result.get('plot_summary', ''),
                        recommendation=result.get('recommendation', ''),
                        source_url=result.get('source_url', ''),
                        cover_image=result.get('cover_image', ''),
                        keywords=result.get('keywords', query),
                        search_score=result.get('search_score', 0.0)
                    )
                    db.add(novel)
                    saved_count += 1
                else:
                    # 更新现有记录
                    existing_novel.search_count += 1
                    existing_novel.updated_at = datetime.utcnow()

            except Exception as e:
                print(f"保存小说数据错误: {e}")
                continue

        db.commit()

        # 更新搜索历史状态
        search_history.results_count = saved_count
        search_history.status = "completed"
        search_history.completed_at = datetime.utcnow()
        db.commit()

        # 通过 WebSocket 广播完成消息
        await manager.broadcast({
            "search_id": search_id,
            "status": "completed",
            "results_count": saved_count
        })

    except Exception as e:
        print(f"后台搜索错误: {e}")
        # 更新状态为失败
        search_history = db.query(SearchHistory).filter(SearchHistory.id == search_id).first()
        search_history.status = "failed"
        db.commit()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)