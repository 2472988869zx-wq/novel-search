@echo off
echo Hybrid Installation Method
echo ============================
echo.

cd /d "%~dp0backend"

echo Step 1: Create packages directory
if not exist "d:\packages" mkdir d:\packages
cd /d d:\packages

echo Step 2: Download available packages manually
echo Please download these files to d:\packages folder:
echo.
echo 1. fastapi-0.104.1-py3-none-any.whl (you already have)
echo 2. pydantic-2.5.0-py3-none-any.whl
echo 3. pydantic-core-2.14.6-cp39-cp39-win_amd64.whl
echo 4. click-8.1.7-py3-none-any.whl
echo 5. uvicorn-0.24.0-py3-none-any.whl
echo 6. h11-0.14.0-py3-none-any.whl
echo 7. anyio-3.7.1-py3-none-any.whl
echo 8. sniffio-1.3.0-py3-none-any.whl
echo 9. idna-3.4-py3-none-any.whl
echo 10. exceptiongroup-1.2.0-py3-none-any.whl
echo.
echo Download from: https://www.lfd.uci.edu/~gohlke/pythonlibs/
echo Or: https://pypi.org/simple/
echo.
pause

echo Step 3: Install downloaded packages
cd /d "%~dp0backend"
if exist "d:\packages\fastapi-0.104.1-py3-none-any.whl" (
    python -m pip install --no-index --find-links=d:\packages fastapi
)

echo Step 4: Install remaining packages via pip (try multiple methods)
echo Method 1: Default PyPI
python -m pip install --default-timeout=100 uvicorn sqlalchemy aiosqlite httpx beautifulsoup4 websockets python-dotenv

if errorlevel 1 (
    echo Method 1 failed, trying Method 2: Without proxy
    set HTTP_PROXY=
    set HTTPS_PROXY=
    python -m pip install --no-proxy uvicorn sqlalchemy aiosqlite httpx beautifulsoup4 websockets python-dotenv
)

if errorlevel 1 (
    echo Method 2 failed, trying Method 3: Using python -m
    python -m pip install uvicorn sqlalchemy aiosqlite httpx beautifulsoup4 websockets python-dotenv
)

echo Step 5: Verify installation
python -c "import fastapi, uvicorn, sqlalchemy; print('Core packages OK')"

echo.
echo Installation complete!
pause