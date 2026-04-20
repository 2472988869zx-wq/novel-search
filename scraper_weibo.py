import httpx
from bs4 import BeautifulSoup
import json
import asyncio
from typing import List, Dict, Optional
import random
import time

class WeiboScraper:
    def __init__(self):
        self.base_url = "https://s.weibo.com/weibo"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        }
        self.proxies = None  # 如需代理可配置

    async def search_novels(self, query: str, query_type: str = "keyword") -> List[Dict]:
        """搜索微博上的言情小说内容"""
        try:
            # 构建搜索关键词
            search_query = self._build_search_query(query, query_type)

            # 模拟搜索请求
            results = await self._fetch_search_results(search_query)

            # 解析搜索结果
            novels = self._parse_results(results, query)

            return novels

        except Exception as e:
            print(f"微博搜索错误: {e}")
            return []

    def _build_search_query(self, query: str, query_type: str) -> str:
        """根据查询类型构建搜索关键词"""
        keywords_map = {
            "author": f"{query} 原著 小说",
            "plot": f"{query} 言情小说 推荐",
            "keyword": f"{query} 言情小说"
        }
        return keywords_map.get(query_type, f"{query} 言情小说")

    async def _fetch_search_results(self, query: str) -> str:
        """获取搜索结果页面"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                # 添加随机延迟避免被封
                await asyncio.sleep(random.uniform(1, 3))

                params = {
                    'q': query,
                    'typeall': '1',
                    'suball': '1',
                    'timescope': 'custom:2024-01-01:2026-12-31',
                    'page': '1'
                }

                response = await client.get(
                    self.base_url,
                    params=params,
                    headers=self.headers,
                    follow_redirects=True
                )

                if response.status_code == 200:
                    return response.text
                else:
                    print(f"微博搜索失败，状态码: {response.status_code}")
                    return ""

        except Exception as e:
            print(f"获取微博搜索结果错误: {e}")
            return ""

    def _parse_results(self, html: str, query: str) -> List[Dict]:
        """解析搜索结果页面"""
        novels = []

        try:
            soup = BeautifulSoup(html, 'html.parser')

            # 查找搜索结果卡片
            cards = soup.find_all('div', class_='card-wrap')

            for card in cards[:10]:  # 限制返回前10条结果
                try:
                    novel_data = self._parse_card(card, query)
                    if novel_data:
                        novels.append(novel_data)
                except Exception as e:
                    print(f"解析卡片错误: {e}")
                    continue

        except Exception as e:
            print(f"解析结果错误: {e}")

        return novels

    def _parse_card(self, card, query: str) -> Optional[Dict]:
        """解析单个搜索结果卡片"""
        try:
            # 提取文本内容
            content_elem = card.find('p', class_='txt')
            if not content_elem:
                return None

            content = content_elem.get_text(strip=True)

            # 提取作者信息
            author_elem = card.find('a', class_='name')
            author = author_elem.get_text(strip=True) if author_elem else "未知作者"

            # 提取链接
            link_elem = card.find('a', class_='card-wrap')
            source_url = f"https://weibo.com{link_elem['href']}" if link_elem else ""

            # 判断是否为言情小说相关内容
            if not self._is_novel_related(content):
                return None

            # 生成推荐语
            recommendation = self._generate_recommendation(content, query)

            return {
                'title': self._extract_title(content),
                'author': author,
                'platform': 'weibo',
                'plot_summary': content[:200] + '...' if len(content) > 200 else content,
                'recommendation': recommendation,
                'source_url': source_url,
                'search_score': random.uniform(0.5, 1.0),  # 模拟热度评分
                'keywords': query
            }

        except Exception as e:
            print(f"解析单个卡片错误: {e}")
            return None

    def _is_novel_related(self, content: str) -> bool:
        """判断内容是否与言情小说相关"""
        novel_keywords = ['小说', '言情', '书', '阅读', '作者', '主角', '男主', '女主']
        return any(keyword in content for keyword in novel_keywords)

    def _extract_title(self, content: str) -> str:
        """从内容中提取标题"""
        # 取第一句话作为标题
        sentences = content.split('。')
        if sentences:
            title = sentences[0][:50]
            return title if title else "言情小说推荐"
        return "言情小说推荐"

    def _generate_recommendation(self, content: str, query: str) -> str:
        """根据内容生成推荐语"""
        recommendations = [
            f"微博用户热议的{query}相关言情小说",
            f"关于{query}的精彩言情小说分享",
            f"微博推荐: {query}主题言情小说"
        ]
        return random.choice(recommendations)

# 测试函数
async def test_weibo_scraper():
    scraper = WeiboScraper()
    results = await scraper.search_novels("霸道总裁", "keyword")
    print(f"找到 {len(results)} 条结果")
    for result in results[:3]:
        print(f"标题: {result['title']}")
        print(f"作者: {result['author']}")
        print(f"概要: {result['plot_summary']}")
        print("-" * 50)