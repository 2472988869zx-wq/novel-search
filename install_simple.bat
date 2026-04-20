@echo off
chcp 936 >nul
cd /d "%~dp0backend"
echo Installing dependencies...
python --version
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv
echo.
echo Installation completed!
echo Check if installation successful:
python -c "import fastapi, uvicorn, sqlalchemy; print('Dependencies installed successfully!')"
pause