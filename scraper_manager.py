from scraper_weibo import WeiboScraper
from scraper_xiaohongshu import XiaoHongShuScraper
from scraper_douban import DoubanScraper
from scraper_jinjiang import JinjiangScraper
from typing import List, Dict
import asyncio
from datetime import datetime

class ScraperManager:
    def __init__(self):
        self.weibo_scraper = WeiboScraper()
        self.xiaohongshu_scraper = XiaoHongShuScraper()
        self.douban_scraper = DoubanScraper()
        self.jinjiang_scraper = JinjiangScraper()

    async def search_all_platforms(self, query: str, query_type: str, platforms: List[str]) -> List[Dict]:
        """在所有指定平台上搜索"""
        results = []
        tasks = []

        # 根据平台列表创建爬取任务
        if 'weibo' in platforms:
            tasks.append(('weibo', self.weibo_scraper.search_novels(query, query_type)))

        if 'xiaohongshu' in platforms:
            tasks.append(('xiaohongshu', self.xiaohongshu_scraper.search_novels(query, query_type)))

        if 'douban' in platforms:
            tasks.append(('douban', self.douban_scraper.search_novels(query, query_type)))

        if 'jinjiang' in platforms:
            tasks.append(('jinjiang', self.jinjiang_scraper.search_novels(query, query_type)))

        # 并发执行所有爬虫任务
        if tasks:
            task_results = await asyncio.gather(
                *[task[1] for task in tasks],
                return_exceptions=True
            )

            # 处理结果
            for i, result in enumerate(task_results):
                if isinstance(result, Exception):
                    print(f"{tasks[i][0]} 平台搜索失败: {result}")
                elif isinstance(result, list):
                    results.extend(result)

        # 对结果进行排序和去重
        results = self._deduplicate_and_sort(results)

        return results

    def _deduplicate_and_sort(self, results: List[Dict]) -> List[Dict]:
        """去重并按相关性排序"""
        if not results:
            return []

        # 按标题去重
        seen_titles = set()
        unique_results = []

        for result in results:
            title = result.get('title', '')
            if title and title not in seen_titles:
                seen_titles.add(title)
                unique_results.append(result)

        # 按搜索评分排序
        unique_results.sort(key=lambda x: x.get('search_score', 0), reverse=True)

        return unique_results

    async def update_novel_data(self, novel_id: int, platform: str) -> Dict:
        """更新已有小说的数据"""
        try:
            if platform == 'weibo':
                # 这里可以实现从微博获取更新数据的逻辑
                pass
            elif platform == 'xiaohongshu':
                # 这里可以实现从小红书获取更新数据的逻辑
                pass
            elif platform == 'douban':
                # 这里可以实现从豆瓣获取更新数据的逻辑
                pass
            elif platform == 'jinjiang':
                # 这里可以实现从晋江获取更新数据的逻辑
                pass

            return {}
        except Exception as e:
            print(f"更新小说数据错误: {e}")
            return {}

# 单例模式的爬虫管理器
_scraper_manager = None

def get_scraper_manager():
    global _scraper_manager
    if _scraper_manager is None:
        _scraper_manager = ScraperManager()
    return _scraper_manager