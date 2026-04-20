@echo off
cd /d "%~dp0backend"
python --version
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv
python -c "import fastapi; print('Done')"
pause