import httpx
from bs4 import BeautifulSoup
import json
import asyncio
from typing import List, Dict, Optional
import random
import re

class DoubanScraper:
    def __init__(self):
        self.base_url = "https://book.douban.com"
        self.search_url = "https://search.douban.com/book/search"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Upgrade-Insecure-Requests': '1',
        }

    async def search_novels(self, query: str, query_type: str = "keyword") -> List[Dict]:
        """搜索豆瓣读书上的言情小说"""
        try:
            # 构建搜索关键词
            search_query = self._build_search_query(query, query_type)

            # 获取搜索结果
            results = await self._fetch_search_results(search_query)

            # 解析搜索结果
            novels = self._parse_results(results, query)

            return novels

        except Exception as e:
            print(f"豆瓣搜索错误: {e}")
            return []

    def _build_search_query(self, query: str, query_type: str) -> str:
        """根据查询类型构建搜索关键词"""
        keywords_map = {
            "author": f"{query} 言情小说",
            "plot": f"{query} 言情小说",
            "keyword": f"{query} 言情小说"
        }
        return keywords_map.get(query_type, f"{query} 言情小说")

    async def _fetch_search_results(self, query: str) -> str:
        """获取豆瓣搜索结果页面"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                # 添加随机延迟避免被封
                await asyncio.sleep(random.uniform(2, 4))

                params = {
                    'search_text': query,
                    'cat': '1001',  # 图书分类
                    'start': '0'
                }

                response = await client.get(
                    self.search_url,
                    params=params,
                    headers=self.headers,
                    follow_redirects=True
                )

                if response.status_code == 200:
                    return response.text
                else:
                    print(f"豆瓣搜索失败，状态码: {response.status_code}")
                    return ""

        except Exception as e:
            print(f"获取豆瓣搜索结果错误: {e}")
            return ""

    def _parse_results(self, html: str, query: str) -> List[Dict]:
        """解析搜索结果页面"""
        novels = []

        try:
            soup = BeautifulSoup(html, 'html.parser')

            # 查找搜索结果列表
            item_list = soup.find('div', class_='item-list')
            if not item_list:
                return novels

            # 查找所有书籍条目
            items = item_list.find_all('div', class_='item')[:10]  # 限制返回前10条结果

            for item in items:
                try:
                    novel_data = self._parse_book_item(item, query)
                    if novel_data:
                        novels.append(novel_data)
                except Exception as e:
                    print(f"解析书籍条目错误: {e}")
                    continue

        except Exception as e:
            print(f"解析豆瓣结果错误: {e}")

        return novels

    def _parse_book_item(self, item, query: str) -> Optional[Dict]:
        """解析单个书籍条目"""
        try:
            # 提取书籍信息
            info = item.find('div', class_='info')
            if not info:
                return None

            # 提取标题和链接
            title_elem = info.find('h2')
            title = title_elem.get_text(strip=True) if title_elem else ""

            link_elem = title_elem.find('a') if title_elem else None
            book_url = link_elem['href'] if link_elem else ""

            # 提取作者信息
            author_elem = info.find('span', class_='author')
            author = author_elem.get_text(strip=True) if author_elem else "未知作者"

            # 提取评分
            rating_elem = info.find('span', class_='rating_nums')
            rating = rating_elem.get_text(strip=True) if rating_elem else "0.0"

            # 提取简介
            desc_elem = info.find('p', class_='abstract')
            description = desc_elem.get_text(strip=True) if desc_elem else ""

            # 提取封面图片
            pic_elem = item.find('div', class_='pic')
            img_elem = pic_elem.find('img') if pic_elem else None
            cover_image = img_elem['src'] if img_elem else ""

            # 判断是否为言情小说
            if not self._is_romance_novel(title, description):
                return None

            # 生成推荐语
            recommendation = self._generate_recommendation(title, rating, description, query)

            # 计算搜索评分（基于豆瓣评分）
            search_score = self._calculate_search_score(rating, query, title, description)

            return {
                'title': title[:100] if title else f"豆瓣{query}推荐",
                'author': author,
                'platform': 'douban',
                'plot_summary': description[:200] + '...' if len(description) > 200 else description,
                'recommendation': recommendation,
                'source_url': book_url,
                'cover_image': cover_image,
                'search_score': search_score,
                'keywords': query,
                'rating': rating
            }

        except Exception as e:
            print(f"解析单个书籍错误: {e}")
            return None

    def _is_romance_novel(self, title: str, description: str) -> bool:
        """判断是否为言情小说"""
        content = title + " " + description
        romance_keywords = [
            '言情', '爱情', '浪漫', '甜宠', '虐文', '校园', '都市',
            '古代', '现代', '总裁', '王爷', '公主', '青春', '恋爱'
        ]
        return any(keyword in content for keyword in romance_keywords)

    def _generate_recommendation(self, title: str, rating: str, description: str, query: str) -> str:
        """根据书籍信息生成推荐语"""
        try:
            rating_float = float(rating)
            if rating_float >= 8.0:
                return f"豆瓣高评分({rating}推荐)的{query}相关言情小说"
            elif rating_float >= 6.0:
                return f"豆瓣好评的{query}相关言情小说"
            else:
                return f"豆瓣收录的{query}相关言情小说"
        except:
            return f"豆瓣收录的{query}相关言情小说"

    def _calculate_search_score(self, rating: str, query: str, title: str, description: str) -> float:
        """计算搜索评分"""
        try:
            # 基础评分：豆瓣评分
            base_score = float(rating) / 10.0

            # 关键词匹配加成
            keyword_bonus = 0.0
            if query in title:
                keyword_bonus += 0.2
            if query in description:
                keyword_bonus += 0.1

            # 言情小说属性加成
            romance_bonus = 0.1
            romance_keywords = ['言情', '爱情', '浪漫', '甜宠', '虐文']
            if any(keyword in title or keyword in description for keyword in romance_keywords):
                romance_bonus += 0.2

            # 计算最终评分
            final_score = min(base_score + keyword_bonus + romance_bonus, 1.0)
            return final_score

        except Exception as e:
            print(f"计算搜索评分错误: {e}")
            return random.uniform(0.5, 0.8)

    async def get_book_detail(self, book_url: str) -> Optional[Dict]:
        """获取书籍详细信息"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                await asyncio.sleep(random.uniform(2, 4))

                response = await client.get(book_url, headers=self.headers)
                if response.status_code != 200:
                    return None

                soup = BeautifulSoup(response.text, 'html.parser')

                # 提取详细信息
                title_elem = soup.find('h1')
                title = title_elem.get_text(strip=True) if title_elem else ""

                # 提取简介
                summary_elem = soup.find('div', id='link-report')
                summary = summary_elem.get_text(strip=True) if summary_elem else ""

                # 提取作者信息
                author_elem = soup.find('span', class_='author')
                author = author_elem.get_text(strip=True) if author_elem else "未知作者"

                return {
                    'title': title,
                    'author': author,
                    'summary': summary,
                    'source_url': book_url
                }

        except Exception as e:
            print(f"获取书籍详情错误: {e}")
            return None

# 测试函数
async def test_douban_scraper():
    scraper = DoubanScraper()
    results = await scraper.search_novels("三体", "keyword")
    print(f"找到 {len(results)} 条结果")
    for result in results[:3]:
        print(f"标题: {result['title']}")
        print(f"作者: {result['author']}")
        print(f"评分: {result.get('rating', 'N/A')}")
        print(f"概要: {result['plot_summary']}")
        print("-" * 50)

if __name__ == "__main__":
    asyncio.run(test_douban_scraper())