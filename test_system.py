"""
测试脚本 - 验证各个模块功能
"""

import asyncio
import sys
import os

# 添加当前目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import init_db, SessionLocal
from scraper_weibo import WeiboScraper
from scraper_xiaohongshu import XiaoHongShuScraper
from scraper_manager import get_scraper_manager


async def test_database():
    """测试数据库连接"""
    print("🗄️  测试数据库连接...")
    try:
        init_db()
        print("✅ 数据库连接正常")
        return True
    except Exception as e:
        print(f"❌ 数据库连接失败: {e}")
        return False


async def test_weibo_scraper():
    """测试微博爬虫"""
    print("\n🔍 测试微博爬虫...")
    try:
        scraper = WeiboScraper()
        results = await scraper.search_novels("甜宠", "keyword")
        print(f"✅ 微博爬虫测试通过，找到 {len(results)} 条结果")
        if results:
            print(f"   示例结果: {results[0]['title']}")
        return len(results) > 0
    except Exception as e:
        print(f"❌ 微博爬虫测试失败: {e}")
        return False


async def test_xiaohongshu_scraper():
    """测试小红书爬虫"""
    print("\n🔍 测试小红书爬虫...")
    try:
        scraper = XiaoHongShuScraper()
        results = await scraper.search_novels("甜宠", "keyword")
        print(f"✅ 小红书爬虫测试通过，找到 {len(results)} 条结果")
        if results:
            print(f"   示例结果: {results[0]['title']}")
        return len(results) > 0
    except Exception as e:
        print(f"❌ 小红书爬虫测试失败: {e}")
        return False


async def test_scraper_manager():
    """测试爬虫管理器"""
    print("\n🔍 测试爬虫管理器...")
    try:
        manager = get_scraper_manager()
        results = await manager.search_all_platforms(
            "甜宠",
            "keyword",
            ["weibo", "xiaohongshu"]
        )
        print(f"✅ 爬虫管理器测试通过，总共找到 {len(results)} 条结果")
        return len(results) > 0
    except Exception as e:
        print(f"❌ 爬虫管理器测试失败: {e}")
        return False


async def test_database_operations():
    """测试数据库操作"""
    print("\n💾 测试数据库操作...")
    try:
        from database import Novel
        from datetime import datetime

        db = SessionLocal()

        # 创建测试数据
        test_novel = Novel(
            title="测试小说",
            author="测试作者",
            platform="test",
            plot_summary="这是一个测试小说的情节概要",
            recommendation="测试推荐语",
            search_score=0.8
        )

        db.add(test_novel)
        db.commit()
        db.refresh(test_novel)

        # 查询测试数据
        result = db.query(Novel).filter(Novel.title == "测试小说").first()

        if result:
            print(f"✅ 数据库操作测试通过，成功创建和查询数据")
            # 清理测试数据
            db.delete(result)
            db.commit()
            return True
        else:
            print("❌ 数据库查询失败")
            return False

    except Exception as e:
        print(f"❌ 数据库操作测试失败: {e}")
        return False
    finally:
        db.close()


async def run_all_tests():
    """运行所有测试"""
    print("🧪 开始运行测试套件...")
    print("=" * 50)

    results = {
        "数据库连接": await test_database(),
        "数据库操作": await test_database_operations(),
        "微博爬虫": await test_weibo_scraper(),
        "小红书爬虫": await test_xiaohongshu_scraper(),
        "爬虫管理器": await test_scraper_manager(),
    }

    print("\n" + "=" * 50)
    print("📊 测试结果汇总:")
    print("-" * 50)

    passed = 0
    failed = 0

    for test_name, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
        else:
            failed += 1

    print("-" * 50)
    print(f"总计: {passed} 通过, {failed} 失败")

    if failed == 0:
        print("\n🎉 所有测试通过！系统可以正常使用。")
    else:
        print(f"\n⚠️  有 {failed} 个测试失败，请检查相关功能。")

    print("\n💡 提示:")
    print("- 如果爬虫测试失败，可能是网络问题或平台反爬虫机制")
    print("- 即使部分爬虫失败，系统仍然可以使用缓存功能")
    print("- 运行 'python start.bat' (Windows) 或 './start.sh' (Linux/Mac) 启动系统")


if __name__ == "__main__":
    asyncio.run(run_all_tests())