@echo off
chcp 936 >nul
echo ====================================
echo Installation Script
echo ====================================
echo.

cd /d "%~dp0backend"

echo Step 1: Check Python
python --version
if errorlevel 1 (
    echo ERROR: Python not found
    pause
    exit /b 1
)
echo.
echo Step 2: Install packages
echo Please wait...
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv

echo.
echo Step 3: Check installation
python -c "import fastapi, uvicorn, sqlalchemy; print('OK')"

if errorlevel 1 (
    echo Installation failed
    pause
    exit /b 1
)

echo.
echo ====================================
echo Installation Complete!
echo ====================================
echo.
echo To start the application:
echo 1. cd backend
echo 2. python main.py
echo 3. Open frontend/index.html in browser
echo.
pause