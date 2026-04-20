@echo off
REM Simple install script for novel-search dependencies
REM Version: 1.0

echo ====================================
echo Novel Search System - Install
echo ====================================
echo.

REM Change to backend directory
cd /d "%~dp0backend"

echo Current directory: %CD%
echo.

echo Step 1: Check Python
python --version
if errorlevel 1 (
    echo ERROR: Python not found
    echo Please install Python 3.9+ first
    pause
    exit /b 1
)
echo Python OK
echo.

echo Step 2: Install dependencies
echo This may take a few minutes...
pip install fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv

if errorlevel 1 (
    echo.
    echo Install failed, trying with mirror...
    pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv
)

echo.
echo Step 3: Verify installation
python -c "import fastapi, uvicorn, sqlalchemy; print('Dependencies OK')"

if errorlevel 1 (
    echo Verification failed
    pause
    exit /b 1
)

echo.
echo ====================================
echo Installation Complete!
echo ====================================
echo.
echo Next steps:
echo 1. Run: cd backend
echo 2. Run: python main.py
echo 3. Open: frontend/index.html in browser
echo.
pause