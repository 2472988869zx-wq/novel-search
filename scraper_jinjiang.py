import httpx
from bs4 import BeautifulSoup
import json
import asyncio
from typing import List, Dict, Optional
import random
import re
from urllib.parse import urljoin

class JinjiangScraper:
    def __init__(self):
        self.base_url = "https://www.jjwxc.net"
        self.search_url = "https://www.jjwxc.net/search.php"
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate, br',
            'Connection': 'keep-alive',
            'Referer': 'https://www.jjwxc.net/',
        }

    async def search_novels(self, query: str, query_type: str = "keyword") -> List[Dict]:
        """搜索晋江文学城上的言情小说"""
        try:
            # 构建搜索关键词
            search_query = self._build_search_query(query, query_type)

            # 获取搜索结果
            results = await self._fetch_search_results(search_query, query_type)

            # 解析搜索结果
            novels = self._parse_results(results, query)

            return novels

        except Exception as e:
            print(f"晋江搜索错误: {e}")
            return []

    def _build_search_query(self, query: str, query_type: str) -> str:
        """根据查询类型构建搜索关键词"""
        # 晋江搜索关键词保持原样，通过参数控制搜索类型
        return query

    async def _fetch_search_results(self, query: str, query_type: str) -> str:
        """获取晋江搜索结果页面"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                # 添加随机延迟避免被封
                await asyncio.sleep(random.uniform(3, 5))

                # 根据查询类型设置搜索参数
                params = self._build_search_params(query, query_type)

                response = await client.get(
                    self.search_url,
                    params=params,
                    headers=self.headers,
                    follow_redirects=True
                )

                if response.status_code == 200:
                    return response.text
                else:
                    print(f"晋江搜索失败，状态码: {response.status_code}")
                    return ""

        except Exception as e:
            print(f"获取晋江搜索结果错误: {e}")
            return ""

    def _build_search_params(self, query: str, query_type: str) -> Dict:
        """构建搜索参数"""
        params = {
            't': '1',  # 搜索类型：1=文章
        }

        # 根据查询类型设置不同的搜索字段
        if query_type == "author":
            params.update({
                'kw': query,
                's': '2',  # 按作者搜索
            })
        elif query_type == "plot":
            params.update({
                'kw': query,
                's': '4',  # 按简介搜索
            })
        else:  # keyword
            params.update({
                'kw': query,
                's': '1',  # 按标题搜索
            })

        return params

    def _parse_results(self, html: str, query: str) -> List[Dict]:
        """解析搜索结果页面"""
        novels = []

        try:
            soup = BeautifulSoup(html, 'html.parser')

            # 查找搜索结果列表（晋江的页面结构可能需要调整）
            result_divs = soup.find_all('div', class_=re.compile('.*result.*|.*item.*|.*article.*'))

            # 如果没有找到结果，尝试其他选择器
            if not result_divs:
                # 尝试查找包含小说链接的元素
                result_divs = soup.find_all('li')
                if not result_divs:
                    result_divs = soup.find_all('div', class_=re.compile('.*'))

            # 限制处理数量
            for div in result_divs[:15]:
                try:
                    novel_data = self._parse_novel_div(div, query)
                    if novel_data:
                        novels.append(novel_data)
                except Exception as e:
                    continue

        except Exception as e:
            print(f"解析晋江结果错误: {e}")

        return novels

    def _parse_novel_div(self, div, query: str) -> Optional[Dict]:
        """解析单个小说条目"""
        try:
            # 提取标题和链接
            title_elem = div.find('a', href=re.compile('.*onebook.*|.*novel.*'))
            if not title_elem:
                # 尝试查找任何链接
                title_elem = div.find('a')

            if not title_elem:
                return None

            title = title_elem.get_text(strip=True)
            if not title or len(title) > 200:  # 过滤掉无效标题
                return None

            novel_url = urljoin(self.base_url, title_elem['href'])

            # 提取作者信息
            author_elem = div.find('a', href=re.compile('.*author.*|.*writer.*'))
            if not author_elem:
                # 尝试通过文本模式查找作者
                author_elem = div.find(text=re.compile('.*作者.*|.*Author.*'))
                if author_elem:
                    author = author_elem.split('：')[-1].split(':')[-1].strip()
                else:
                    author = "晋江作者"
            else:
                author = author_elem.get_text(strip=True)

            # 提取简介
            desc_elem = div.find('div', class_=re.compile('.*intro.*|.*desc.*|.*summary.*'))
            if not desc_elem:
                # 尝试获取包含简介的文本
                text_content = div.get_text(strip=True)
                # 简单的启发式方法：取较长的文本段作为简介
                if len(text_content) > 50:
                    description = text_content[:200]
                else:
                    description = "晋江言情小说"
            else:
                description = desc_elem.get_text(strip=True)

            # 提取封面图片（晋江可能没有封面）
            img_elem = div.find('img')
            cover_image = img_elem['src'] if img_elem else ""

            # 提取字数、收藏数等信息
            info_text = div.get_text(strip=True)
            word_count = self._extract_word_count(info_text)
            favorite_count = self._extract_favorite_count(info_text)

            # 生成推荐语
            recommendation = self._generate_recommendation(title, author, description, query)

            # 计算搜索评分
            search_score = self._calculate_search_score(query, title, description, favorite_count)

            return {
                'title': title[:100] if title else f"晋江{query}推荐",
                'author': author,
                'platform': 'jinjiang',
                'plot_summary': description[:200] + '...' if len(description) > 200 else description,
                'recommendation': recommendation,
                'source_url': novel_url,
                'cover_image': cover_image,
                'search_score': search_score,
                'keywords': query,
                'word_count': word_count,
                'favorite_count': favorite_count
            }

        except Exception as e:
            return None

    def _extract_word_count(self, text: str) -> str:
        """提取字数信息"""
        # 查找字数模式
        word_patterns = [
            r'(\d+(?:\.\d+)?)\s*[万千]?字',
            r'字数[：:]\s*(\d+(?:\.\d+)?)',
        ]

        for pattern in word_patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0)

        return "未知"

    def _extract_favorite_count(self, text: str) -> str:
        """提取收藏数信息"""
        # 查找收藏数模式
        favorite_patterns = [
            r'收藏[：:]\s*(\d+(?:\.\d+)?)',
            r'(\d+(?:\.\d+)?)\s*收藏',
        ]

        for pattern in favorite_patterns:
            match = re.search(pattern, text)
            if match:
                return match.group(0)

        return "未知"

    def _generate_recommendation(self, title: str, author: str, description: str, query: str) -> str:
        """根据小说信息生成推荐语"""
        # 基于内容生成推荐语
        if '甜' in title or '甜' in description:
            return f"晋江热门甜宠文：{query}主题推荐"
        elif '虐' in title or '虐' in description:
            return f"晋江经典虐心文：{query}主题推荐"
        elif '校园' in title or '校园' in description:
            return f"晋江青春校园文：{query}主题推荐"
        elif '古代' in title or '宫廷' in title:
            return f"晋江古代言情：{query}主题推荐"
        elif '现代' in title or '都市' in description:
            return f"晋江现代都市：{query}主题推荐"
        else:
            return f"晋江精选{query}主题言情小说"

    def _calculate_search_score(self, query: str, title: str, description: str, favorite_count: str) -> float:
        """计算搜索评分"""
        try:
            # 基础评分
            base_score = 0.6

            # 关键词匹配加成
            if query in title:
                base_score += 0.2
            if query in description:
                base_score += 0.1

            # 收藏数加成
            if favorite_count and favorite_count != "未知":
                # 提取数字
                match = re.search(r'(\d+(?:\.\d+)?)', favorite_count)
                if match:
                    count = float(match.group(1))
                    if count > 10000:
                        base_score += 0.15
                    elif count > 5000:
                        base_score += 0.1
                    elif count > 1000:
                        base_score += 0.05

            # 言情小说热门标签加成
            hot_tags = ['甜宠', '总裁', '王爷', '校园', '青春', '古代', '现代', '都市']
            if any(tag in title or tag in description for tag in hot_tags):
                base_score += 0.1

            # 计算最终评分
            final_score = min(base_score, 1.0)
            return final_score + random.uniform(-0.05, 0.05)  # 添加小的随机波动

        except Exception as e:
            print(f"计算搜索评分错误: {e}")
            return random.uniform(0.5, 0.8)

    async def get_novel_detail(self, novel_url: str) -> Optional[Dict]:
        """获取小说详细信息"""
        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                await asyncio.sleep(random.uniform(3, 5))

                response = await client.get(novel_url, headers=self.headers)
                if response.status_code != 200:
                    return None

                soup = BeautifulSoup(response.text, 'html.parser')

                # 提取详细信息
                title_elem = soup.find('h1') or soup.find('h2')
                title = title_elem.get_text(strip=True) if title_elem else ""

                # 提取简介
                summary_elem = soup.find('div', class_=re.compile('.*intro.*|.*desc.*'))
                summary = summary_elem.get_text(strip=True) if summary_elem else ""

                # 提取作者
                author_elem = soup.find('a', href=re.compile('.*author.*'))
                author = author_elem.get_text(strip=True) if author_elem else "未知作者"

                return {
                    'title': title,
                    'author': author,
                    'summary': summary,
                    'source_url': novel_url
                }

        except Exception as e:
            print(f"获取小说详情错误: {e}")
            return None

# 测试函数
async def test_jinjiang_scraper():
    scraper = JinjiangScraper()
    results = await scraper.search_novels("甜宠", "keyword")
    print(f"找到 {len(results)} 条结果")
    for result in results[:3]:
        print(f"标题: {result['title']}")
        print(f"作者: {result['author']}")
        print(f"概要: {result['plot_summary']}")
        print("-" * 50)

if __name__ == "__main__":
    asyncio.run(test_jinjiang_scraper())