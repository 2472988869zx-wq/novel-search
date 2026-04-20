@echo off
echo 🔍 言情小说搜索系统 - 问题诊断和修复
echo ====================================
echo.

REM 切换到脚本所在目录
cd /d "%~dp0"

echo 📋 第一步: 检查 Python 环境
python --version
if errorlevel 1 (
    echo ❌ Python 未安装或未添加到 PATH
    echo 请先安装 Python 3.8 或更高版本
    pause
    exit /b 1
)
echo ✅ Python 环境正常
echo.

echo 📋 第二步: 检查项目文件
if not exist "backend\main.py" (
    echo ❌ 后端主文件不存在
    pause
    exit /b 1
)
if not exist "frontend\index.html" (
    echo ❌ 前端文件不存在
    pause
    exit /b 1
)
echo ✅ 项目文件完整
echo.

echo 📋 第三步: 安装依赖包
cd backend
echo 正在安装依赖包...
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo ❌ 依赖包安装失败
    echo 尝试手动安装: pip install fastapi uvicorn sqlalchemy httpx beautifulsoup4 pydantic
    pause
    exit /b 1
)
echo ✅ 依赖包安装完成
cd ..
echo.

echo 📋 第四步: 运行诊断脚本
cd backend
echo 运行诊断脚本...
python diagnose.py
echo.
cd ..

echo 📋 第五步: 选择启动模式
echo.
echo 1. 启动��化版服务器 (推荐用于测试)
echo 2. 启动完整版服务器
echo 3. 打开测试界面
echo 4. 退出
echo.
set /p choice="请选择 (1-4): "

if "%choice%"=="1" (
    echo.
    echo 🚀 启动简化版服务器...
    echo 📱 API 文档: http://localhost:8000/docs
    echo 🧪 测试界面: 在浏览器中打开 frontend\test.html
    echo.
    cd backend
    python main_simple.py
) else if "%choice%"=="2" (
    echo.
    echo 🚀 启动完整版服务器...
    echo 📱 API 文档: http://localhost:8000/docs
    echo 🌐 前端界面: 在浏览器中打开 frontend\index.html
    echo.
    cd backend
    python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
) else if "%choice%"=="3" (
    echo.
    echo 🧪 打开测试界面...
    echo 请在浏览器中打开: frontend\test.html
    echo.
    start frontend\test.html
    echo 如果浏览器没有打开，请手动打开上述文件
    pause
) else (
    echo 退出
    exit /b 0
)

pause