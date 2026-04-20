"""
诊断脚本 - 检查系统配置和常见问题
"""

import sys
import os
import asyncio
import json
from pathlib import Path

# 添加当前目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def check_python_version():
    """检查 Python 版本"""
    print("🐍 检查 Python 版本...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python 版本: {version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print(f"❌ Python 版本过低: {version.major}.{version.minor}.{version.micro}")
        print("   需要 Python 3.8 或更高版本")
        return False


def check_dependencies():
    """检查依赖包"""
    print("\n📦 检查依赖包...")

    required_packages = [
        'fastapi',
        'uvicorn',
        'sqlalchemy',
        'httpx',
        'beautifulsoup4',
        'pydantic',
        'websockets'
    ]

    missing_packages = []

    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - 未安装")
            missing_packages.append(package)

    if missing_packages:
        print(f"\n❌ 缺少以下依赖包: {', '.join(missing_packages)}")
        print("   请运行: pip install -r requirements.txt")
        return False

    return True


def check_file_structure():
    """检查文件结构"""
    print("\n📁 检查文件结构...")

    required_files = [
        'main.py',
        'database.py',
        'schemas.py',
        'scraper_weibo.py',
        'scraper_xiaohongshu.py',
        'scraper_manager.py'
    ]

    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - 文件不存在")
            all_exist = False

    return all_exist


def check_database():
    """检查数据库"""
    print("\n🗄️  检查数据库...")

    try:
        from database import init_db, engine, Base
        init_db()
        print("✅ 数据库初始化成功")

        # 检查数据库文件
        db_files = list(Path('.').glob('*.db'))
        if db_files:
            print(f"✅ 数据库文件: {db_files[0]}")
            size = db_files[0].stat().st_size
            print(f"   大小: {size} bytes")
        else:
            print("⚠️  数据库文件未创建（将在首次使用时创建）")

        return True

    except Exception as e:
        print(f"❌ 数据库检查失败: {e}")
        return False


def check_imports():
    """检查模块导入"""
    print("\n📥 检查模块导入...")

    try:
        from database import init_db, get_db
        print("✅ database 模块")

        from schemas import NovelCreate, SearchRequest
        print("✅ schemas 模块")

        from scraper_weibo import WeiboScraper
        print("✅ scraper_weibo 模块")

        from scraper_xiaohongshu import XiaoHongShuScraper
        print("✅ scraper_xiaohongshu 模块")

        from scraper_manager import get_scraper_manager
        print("✅ scraper_manager 模块")

        from main import app
        print("✅ main 模块")

        return True

    except Exception as e:
        print(f"❌ 模块导入失败: {e}")
        import traceback
        traceback.print_exc()
        return False


def check_frontend_config():
    """检查前端配置"""
    print("\n🌐 检查前端配置...")

    frontend_path = Path('../frontend/index.html')
    if not frontend_path.exists():
        print("⚠️  前端文件不存在")
        return False

    try:
        with open(frontend_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # 检查 API 地址配置
        if 'http://localhost:8000' in content:
            print("✅ 前端 API 地址: http://localhost:8000")
            return True
        else:
            print("⚠️  前端 API 地址可能配置不正确")
            return False

    except Exception as e:
        print(f"❌ 前端配置检查失败: {e}")
        return False


def check_network():
    """检查网络连接"""
    print("\n🌐 检查网络连接...")

    import httpx

    try:
        # 测试基本网络连接
        response = httpx.get("https://www.baidu.com", timeout=5)
        if response.status_code == 200:
            print("✅ 网络连接正常")
            return True
        else:
            print(f"⚠️  网络连接异常，状态码: {response.status_code}")
            return False

    except Exception as e:
        print(f"❌ 网络连接检查失败: {e}")
        return False


def create_fix_script():
    """创建修复脚本"""
    print("\n🔧 创建修复脚本...")

    fix_script = '''#!/usr/bin/env python3
"""
快速修复脚本 - 解决常见问题
"""

import sys
import os
import subprocess

def install_dependencies():
    """安装依赖包"""
    print("📦 安装依赖包...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ 依赖包安装完成")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 依赖包安装失败: {e}")
        return False

def init_database():
    """初始化数据库"""
    print("🗄️  初始化数据库...")
    try:
        from database import init_db
        init_db()
        print("✅ 数据库初始化完成")
        return True
    except Exception as e:
        print(f"❌ 数据库初始化失败: {e}")
        return False

def test_server():
    """测试服务器启动"""
    print("🚀 测试服务器启动...")
    try:
        import uvicorn
        from main import app

        print("服务器配置检查完成")
        print("请运行以下命令启动服务器:")
        print("python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload")
        return True

    except Exception as e:
        print(f"❌ 服务器检查失败: {e}")
        return False

if __name__ == "__main__":
    print("🔧 开始修复常见问题...")

    results = {
        "依赖包": install_dependencies(),
        "数据库": init_database(),
        "服务器": test_server()
    }

    print("\\n" + "="*50)
    print("📊 修复结果:")
    for task, success in results.items():
        status = "✅ 成功" if success else "❌ 失败"
        print(f"{task}: {status}")

    if all(results.values()):
        print("\\n🎉 所有问题已修复！可以启动服务器了。")
    else:
        print("\\n⚠️  还有问题需要手动解决。")
'''

    try:
        with open('fix_issues.py', 'w', encoding='utf-8') as f:
            f.write(fix_script)
        print("✅ 修复脚本已创建: fix_issues.py")
        return True
    except Exception as e:
        print(f"❌ 创建修复脚本失败: {e}")
        return False


def main():
    """主诊断函数"""
    print("🔍 开始诊断系统问题...")
    print("="*60)

    results = {
        "Python 版本": check_python_version(),
        "依赖包": check_dependencies(),
        "文件结构": check_file_structure(),
        "数据库": check_database(),
        "模块导入": check_imports(),
        "前端配置": check_frontend_config(),
        "网络连接": check_network()
    }

    print("\n" + "="*60)
    print("📊 诊断结果总结:")
    print("-"*60)

    passed = 0
    failed = 0

    for check, result in results.items():
        status = "✅ 通过" if result else "❌ 失败"
        print(f"{check}: {status}")
        if result:
            passed += 1
        else:
            failed += 1

    print("-"*60)
    print(f"总计: {passed} 通过, {failed} 失败")

    # 提供修复建议
    if failed > 0:
        print("\n🔧 修复建议:")
        print("1. 如果依赖包缺失，运行: pip install -r requirements.txt")
        print("2. 如果数据库有问题，删除 *.db 文件后重新运行")
        print("3. 如果模块导入失败，检查 Python 路径和环境")
        print("4. 创建并运行修复脚本: python fix_issues.py")

        # 创建修复脚本
        create_fix_script()
    else:
        print("\n🎉 所有检查通过！")
        print("现在可以启动服务器:")
        print("python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload")


if __name__ == "__main__":
    main()