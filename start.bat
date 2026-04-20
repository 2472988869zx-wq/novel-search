@echo off
echo 🚀 启动言情小说搜索系统...

REM 检查 Python 环境
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python 未安装，请先安装 Python
    pause
    exit /b 1
)

REM 检查是否在项目根目录
if not exist "README.md" (
    echo ❌ 请在项目根目录运行此脚本
    pause
    exit /b 1
)

REM 安装后端依赖
echo 📦 安装后端依赖...
cd backend
pip install -r requirements.txt

REM 初始化数据库
echo 🗄️ 初始化数据库...
python -c "from database import init_db; init_db()"
echo ✅ 数据库初始化完成

REM 启动后端服务
echo 🚀 启动后端服务...
echo 后端服务将在 http://localhost:8000 启动
echo API 文档: http://localhost:8000/docs
echo.
echo 请在浏览器中打开 frontend\index.html 使用应用
echo.

cd ..
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

pause