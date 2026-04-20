# Manual Installation Guide
# Step by step installation instructions

## Option 1: Simple Installation (Recommended)

### Step 1: Open Command Prompt
1. Press Win + R
2. Type: cmd
3. Press Enter

### Step 2: Navigate to project directory
```
cd d:\fuxin\Git\novel-search\backend
```

### Step 3: Install dependencies
Choose one command below:

**Option A - With Tsinghua mirror (China):**
```
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv
```

**Option B - With Aliyun mirror (China):**
```
pip install -i https://mirrors.aliyun.com/pypi/simple/ fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv
```

**Option C - Default (may be slow):**
```
pip install fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv
```

### Step 4: Verify installation
```
python -c "import fastapi, uvicorn, sqlalchemy; print('Installation successful!')"
```

### Step 5: Start the application
```
python main.py
```

### Step 6: Open frontend
Open file: `d:\fuxin\Git\novel-search\frontend\index.html` in your browser

## Option 2: Using batch files

Try these batch files in order:
1. `install_simple.bat` - Simple English version
2. `install_en.bat` - Detailed English version
3. `install_cn.bat` - Chinese version

## Troubleshooting

### Problem: pip not found
**Solution:**
- Make sure Python is installed
- Add Python to PATH
- Reinstall Python with "Add to PATH" option checked

### Problem: Network error
**Solution:**
- Use mirror commands (Option A or B)
- Check internet connection
- Try different mirror source

### Problem: Permission error
**Solution:**
- Run Command Prompt as Administrator
- Or use: `pip install --user ...`

### Problem: Python version error
**Solution:**
- Check Python version: `python --version`
- Need Python 3.9 or higher
- Download from: https://www.python.org/downloads/

## Quick Test

After installation, test if everything works:
```
cd d:\fuxin\Git\novel-search\backend
python test_system.py
```

## Next Steps

1. Start backend: `python main.py`
2. Open frontend: Double-click `frontend/index.html`
3. Search for novels!

## Need Help?

If you still have problems:
1. Check Python version: `python --version`
2. Check pip version: `pip --version`
3. Try installing one package at a time
4. Contact for support