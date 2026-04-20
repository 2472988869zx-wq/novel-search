import httpx
from bs4 import BeautifulSoup
import json
import asyncio
from typing import List, Dict, Optional
import random
import time
import re

class XiaoHongShuScraper:
    def __init__(self):
        self.base_url = "https://www.xiaohongshu.com"
        self.search_api = "https://www.xiaohongshu.com/fe_api/burdock/search/v1/search"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1',
            'Accept': 'application/json, text/plain, */*',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'X-S': '',  # 需要动态生成
            'X-T': '',  # 需要动态生成
        }

    async def search_novels(self, query: str, query_type: str = "keyword") -> List[Dict]:
        """搜索小红书上的言情小说内容"""
        try:
            search_query = self._build_search_query(query, query_type)

            # 小红书需要模拟移动端请求
            results = await self._fetch_search_results(search_query)

            novels = self._parse_results(results, query)

            return novels

        except Exception as e:
            print(f"小红书搜索错误: {e}")
            return []

    def _build_search_query(self, query: str, query_type: str) -> str:
        """根据查询类型构建搜索关键词"""
        keywords_map = {
            "author": f"{query} 小说推荐",
            "plot": f"{query} 言情",
            "keyword": f"{query} 小说"
        }
        return keywords_map.get(query_type, f"{query} 小说")

    async def _fetch_search_results(self, query: str) -> List[Dict]:
        """获取小红书搜索结果"""
        results = []

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                # 模拟搜索请求
                await asyncio.sleep(random.uniform(2, 4))

                # 小红书搜索URL
                search_url = f"https://www.xiaohongshu.com/search_result?keyword={query}&type=51"

                response = await client.get(
                    search_url,
                    headers=self.headers,
                    follow_redirects=True
                )

                # 尝试从页面中提取数据
                if response.status_code == 200:
                    results = self._extract_from_html(response.text, query)

                # 如果页面抓取失败，尝试API方式
                if not results:
                    results = await self._fetch_via_api(client, query)

        except Exception as e:
            print(f"获取小红书搜索结果错误: {e}")

        return results

    def _extract_from_html(self, html: str, query: str) -> List[Dict]:
        """从HTML页面提取搜索结果"""
        novels = []

        try:
            soup = BeautifulSoup(html, 'html.parser')

            # 查找笔记卡片
            cards = soup.find_all('div', class_='note-item')

            for card in cards[:10]:
                try:
                    novel_data = self._parse_card_html(card, query)
                    if novel_data:
                        novels.append(novel_data)
                except Exception as e:
                    continue

        except Exception as e:
            print(f"解析HTML错误: {e}")

        return novels

    def _parse_card_html(self, card, query: str) -> Optional[Dict]:
        """解析单个笔记卡片"""
        try:
            # 提取标题
            title_elem = card.find('div', class_='title')
            title = title_elem.get_text(strip=True) if title_elem else ""

            # 提取内容
            content_elem = card.find('div', class_='desc')
            content = content_elem.get_text(strip=True) if content_elem else ""

            # 提取作者
            author_elem = card.find('span', class_='author')
            author = author_elem.get_text(strip=True) if author_elem else "未知作者"

            # 提取图片
            img_elem = card.find('img')
            cover_image = img_elem['src'] if img_elem else ""

            # 判断是否为小说相关内容
            if not self._is_novel_related(title + content):
                return None

            return {
                'title': title[:100] if title else f"小红书{query}推荐",
                'author': author,
                'platform': 'xiaohongshu',
                'plot_summary': content[:200] + '...' if len(content) > 200 else content,
                'recommendation': f"小红书热门{query}相关笔记",
                'source_url': '',  # 小红书笔记链接
                'cover_image': cover_image,
                'search_score': random.uniform(0.5, 1.0),
                'keywords': query
            }

        except Exception as e:
            return None

    async def _fetch_via_api(self, client: httpx.AsyncClient, query: str) -> List[Dict]:
        """通过API获取搜索结果（需要处理加密参数）"""
        novels = []

        try:
            # 小红书API需要特殊的签名参数
            # 这里简化处理，实际使用时需要实现签名算法
            api_url = f"https://www.xiaohongshu.com/fe_api/burdock/search/v1/search?keyword={query}&page=1&pageSize=20&sort=general"

            response = await client.get(
                api_url,
                headers=self.headers
            )

            if response.status_code == 200:
                data = response.json()
                if 'data' in data and 'items' in data['data']:
                    for item in data['data']['items']:
                        novel_data = self._parse_api_item(item, query)
                        if novel_data:
                            novels.append(novel_data)

        except Exception as e:
            print(f"API请求错误: {e}")

        return novels

    def _parse_api_item(self, item: Dict, query: str) -> Optional[Dict]:
        """解析API返回的单个笔记"""
        try:
            note_card = item.get('note_card', {})

            title = note_card.get('title', '')
            content = note_card.get('desc', '')
            author = note_card.get('user', {}).get('nickname', '未知作者')

            # 提取图片
            images = note_card.get('image_list', [])
            cover_image = images[0]['url'] if images else ""

            if not self._is_novel_related(title + content):
                return None

            return {
                'title': title[:100] if title else f"小红书{query}推荐",
                'author': author,
                'platform': 'xiaohongshu',
                'plot_summary': content[:200] + '...' if len(content) > 200 else content,
                'recommendation': f"小红书{query}热门推荐",
                'source_url': f"https://www.xiaohongshu.com/discovery/item/{note_card.get('id', '')}",
                'cover_image': cover_image,
                'search_score': random.uniform(0.5, 1.0),
                'keywords': query
            }

        except Exception as e:
            return None

    def _is_novel_related(self, content: str) -> bool:
        """判断内容是否与小说相关"""
        novel_keywords = ['小说', '书', '言情', '甜宠', '虐文', '推荐', '阅读', '好看']
        return any(keyword in content for keyword in novel_keywords)

    def _generate_recommendation(self, title: str, content: str, query: str) -> str:
        """生成推荐语"""
        if '甜' in content or '甜' in title:
            return f"小红书推荐：超甜的{query}言情小说"
        elif '虐' in content or '虐' in title:
            return f"小红书推荐：虐心{query}小说"
        else:
            return f"小红书热门{query}相关小说推荐"

# 测试函数
async def test_xhs_scraper():
    scraper = XiaoHongShuScraper()
    results = await scraper.search_novels("甜宠", "keyword")
    print(f"找到 {len(results)} 条结果")
    for result in results[:3]:
        print(f"标题: {result['title']}")
        print(f"作者: {result['author']}")
        print(f"概要: {result['plot_summary']}")
        print("-" * 50)