@echo off
echo Resetting pip configuration...
pip config list
pip config unset global.index-url
pip config unset global.trusted-host
pip config unset global.proxy
pip config unset install.trusted-host

echo Clearing proxy environment variables...
set HTTP_PROXY=
set HTTPS_PROXY=
set http_proxy=
set https_proxy=
set NO_PROXY=

echo Testing connection...
python -c "import urllib.request; print('Network OK')"

echo Installing without proxy...
python -m pip install --no-proxy fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv

echo If above failed, trying with default PyPI...
python -m pip install --default-timeout=100 fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv

pause