"""
简化版主应用 - 用于测试和调试
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import asyncio
import json
from datetime import datetime

# 简化的数据模型
class SearchResult(BaseModel):
    title: str
    author: str
    platform: str
    plot_summary: str
    recommendation: str
    search_score: float

class SearchRequest(BaseModel):
    query: str
    query_type: str = "keyword"
    platforms: List[str] = ["weibo", "xiaohongshu"]
    use_cache: bool = True

app = FastAPI(title="言情小说搜索API - 简化版")

# CORS 设置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 模拟数据存储
cache_data = {}

@app.get("/")
async def root():
    return {
        "message": "言情小说搜索API - 简化版",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/search")
async def search_novels(request: SearchRequest):
    """搜索小说 - 简化版"""
    try:
        print(f"收到搜索请求: {request.query}")

        # 检查缓存
        cache_key = f"{request.query}_{request.query_type}"
        if cache_key in cache_data and request.use_cache:
            print(f"返回缓存结果: {cache_key}")
            return {
                "status": "completed",
                "message": "从缓存获取结果",
                "search_id": 0,
                "results": cache_data[cache_key],
                "count": len(cache_data[cache_key])
            }

        # 模拟搜索结果
        mock_results = generate_mock_results(request.query, request.platforms)

        # 保存到缓存
        cache_data[cache_key] = mock_results

        return {
            "status": "completed",
            "message": "搜索完成",
            "search_id": 0,
            "results": mock_results,
            "count": len(mock_results)
        }

    except Exception as e:
        print(f"搜索错误: {e}")
        raise HTTPException(status_code=500, detail=f"搜索失败: {str(e)}")

@app.get("/api/status/{search_id}")
async def get_search_status(search_id: int):
    """获取搜索状态"""
    return {
        "search_id": search_id,
        "status": "completed",
        "results_count": 0,
        "platforms": ["weibo", "xiaohongshu"],
        "results": []
    }

@app.get("/api/popular")
async def get_popular_novels(limit: int = 10):
    """获取热门小说"""
    mock_popular = [
        {
            "id": 1,
            "title": "霸道总裁爱上我",
            "author": "网络作家",
            "platform": "weibo",
            "plot_summary": "经典霸道总裁言情小说，讲述了普通女孩与霸道总裁的爱情故事...",
            "recommendation": "微博热门推荐",
            "search_score": 0.9,
            "search_count": 1000,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        },
        {
            "id": 2,
            "title": "甜宠萌妻：总裁老公太会撩",
            "author": "甜宠文作者",
            "platform": "xiaohongshu",
            "plot_summary": "超甜宠文，男主温柔体贴，女主可爱迷糊...",
            "recommendation": "小红书高赞推荐",
            "search_score": 0.85,
            "search_count": 800,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        }
    ]

    return {
        "results": mock_popular[:limit],
        "count": len(mock_popular[:limit])
    }

def generate_mock_results(query: str, platforms: List[str]) -> List[dict]:
    """生成模拟搜索结果"""
    results = []

    # 微博结果
    if "weibo" in platforms:
        results.append({
            "id": 1,
            "title": f"微博热搜: {query}相关小说推荐",
            "author": "微博用户",
            "platform": "weibo",
            "plot_summary": f"关于{query}的精彩言情小说推荐，包含多个热门作品...",
            "recommendation": f"微博用户热议的{query}相关言情小说",
            "source_url": "https://weibo.com",
            "search_score": 0.8,
            "search_count": 500,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        })

    # 小红书结果
    if "xiaohongshu" in platforms:
        results.append({
            "id": 2,
            "title": f"小红书笔记: {query}小说合集",
            "author": "小红书博主",
            "platform": "xiaohongshu",
            "plot_summary": f"整理了多本关于{query}的优质言情小说，值得一看...",
            "recommendation": f"小红书热门{query}相关小说推荐",
            "source_url": "https://xiaohongshu.com",
            "search_score": 0.75,
            "search_count": 300,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat()
        })

    return results

if __name__ == "__main__":
    import uvicorn
    print("🚀 启动简化版服务器...")
    print("📱 API 文档: http://localhost:8000/docs")
    print("🔍 健康检查: http://localhost:8000/health")
    uvicorn.run(app, host="0.0.0.0", port=8000)