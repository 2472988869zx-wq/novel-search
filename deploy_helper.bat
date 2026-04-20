@echo off
echo ====================================
echo Novel Search - Cloud Deployment Helper
echo ====================================
echo.

echo Step 1: Initialize Git Repository
cd /d d:\fuxin\Git\novel-search
if not exist ".git" (
    git init
    echo Git repository initialized
) else (
    echo Git repository already exists
)
echo.

echo Step 2: Add all files to Git
git add .
echo Files added to git
echo.

echo Step 3: Create initial commit
git commit -m "Initial commit: 言情小说搜索系统支持微博、小红书、豆瓣、晋江"
echo.
echo Step 4: Prepare for GitHub push
echo.
echo ====================================
echo NEXT STEPS:
echo ====================================
echo.
echo 1. Create GitHub repository:
echo    - Go to: https://github.com/new
echo    - Repository name: novel-search
echo    - Make it Public
echo    - DO NOT initialize README
echo.
echo 2. Connect to GitHub (replace YOUR_USERNAME):
echo    git remote add origin https://github.com/YOUR_USERNAME/novel-search.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 3. Deploy to Railway:
echo    - Go to: https://railway.app/
echo    - Click "New Project" -> "Deploy from GitHub repo"
echo    - Select your novel-search repository
echo    - Wait for automatic deployment
echo.
echo 4. Deploy frontend to Vercel:
echo    - Go to: https://vercel.com/
echo    - Click "New Project"
echo    - Select your novel-search repository
echo    - Set Root Directory to: frontend
echo    - Click "Deploy"
echo.
echo For detailed instructions, see: CLOUD_DEPLOYMENT_GUIDE.md
echo.
pause