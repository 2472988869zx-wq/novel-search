# 言情小说搜索系统 - 免费部署指南

## 📋 项目概述

基于爬虫的言情小说搜索应用，支持以下平台：
- 微博
- 小红书
- 豆瓣读书 ✨ 新增
- 晋江文学城 ✨ 新增

## 🚀 快速开始

### 前置要求

- Python 3.9+
- Git
- GitHub 账户（用于云部署）

### 本地测试

```bash
# 1. 安装依赖
cd backend
pip install fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv

# 2. 启动后端
python main.py

# 3. 打开前端
# 在浏览器中打开 frontend/index.html
```

## ☁️ 免费云部署方案

### 方案一：Railway（推荐）

**优势：**
- ✅ 完全免费（个人使用）
- ✅ 自动 HTTPS
- ✅ 简单配置
- ✅ 良好的性能

**步骤：**

1. **准备代码**
   ```bash
   cd novel-search
   git init
   git add .
   git commit -m "Initial commit"
   # 推送到 GitHub
   ```

2. **部署到 Railway**
   - 访问 https://railway.app/
   - 点击 "New Project" → "Deploy from GitHub repo"
   - 选择你的仓库
   - Railway 会自动识别 Python 项目

3. **配置环境变量**（可选）
   - 在 Railway 项目设置中添加：
     - `PORT`: 8000
     - `PYTHON_VERSION`: 3.9

4. **获取访问地址**
   - 部署完成后，Railway 会提供 URL
   - 类似：`https://your-app-name.up.railway.app`

### 方案二：Render

**优势：**
- ✅ 免费额度充足
- ✅ 支持持久化存储
- ✅ 良好的文档

**步骤：**

1. **创建 Render 账户**
   - 访问 https://render.com/
   - 使用 GitHub 账户登录

2. **部署 Web Service**
   - 点击 "New +" → "Web Service"
   - 连接你的 GitHub 仓库
   - 配置：
     - **Name**: novel-search
     - **Environment**: Python 3
     - **Build Command**: `pip install -r backend/requirements.txt`
     - **Start Command**: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

3. **部署完成**
   - Render 会提供访问 URL
   - 类似：`https://novel-search.onrender.com`

### 方案三：Vercel（前端）+ Railway（后端）

**优势：**
- ✅ 前端部署更快
- ✅ 全球 CDN
- ✅ 自定义域名

**步骤：**

1. **后端部署到 Railway**（同上）

2. **前端部署到 Vercel**
   - 访问 https://vercel.com/
   - 点击 "New Project"
   - 导入你的 GitHub 仓库
   - 设置根目录为 `frontend`
   - 部署完成

3. **修改前端 API 地址**
   - 在 `frontend/index.html` 中
   - 将所有 `http://localhost:8000` 替换为你的 Railway URL

## 🔧 配置前端连接后端

### 方法一：直接修改 HTML 文件

在 `frontend/index.html` 中，将：

```javascript
const response = await axios.post('http://localhost:8000/api/search', {
```

改为：

```javascript
const response = await axios.post('https://your-app.railway.app/api/search', {
```

同样修改 WebSocket 连接：

```javascript
const wsUrl = `ws://localhost:8000/ws/${this.searchId}`;
```

改为：

```javascript
const wsUrl = `wss://your-app.railway.app/ws/${this.searchId}`;
```

### 方法二：使用环境变量（推荐）

创建 `frontend/config.js`：

```javascript
window.API_BASE_URL = window.location.hostname === 'localhost'
    ? 'http://localhost:8000'
    : 'https://your-app.railway.app';
```

在 `index.html` 中引入：

```html
<script src="config.js"></script>
```

## 📊 免费额度对比

| 平台 | 免费额度 | 限制 | 适用场景 |
|------|---------|------|---------|
| Railway | $5/月 | 512MB RAM, 1GB 存储 | 个人使用 ⭐推荐 |
| Render | $5/月 | 512MB RAM, 10GB 流量 | 中等项目 |
| Vercel | 无限 | 仅静态文件 | 前端部署 ⭐推荐 |

## 🎯 部署后优化

### 1. 性能优化

- ✅ 已启用数据库缓存
- ✅ 已实现异步处理
- ✅ 已添加随机延迟避免反爬

### 2. 监控和日志

- Railway 自动收集日志
- 检查 `/api/status` 端点
- 监控搜索成功率

### 3. 安全设置

在后端 `main.py` 中修改 CORS 设置：

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://your-frontend.vercel.app"],  # 限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 🐛 常见问题

### 1. 部署后爬虫失败？

**原因：** 云平台 IP 可能被限制

**解决方案：**
- 增加爬虫延迟（在爬虫文件中）
- 使用代理服务（需要额外配置）
- 降低搜索频率

### 2. 前端无法连接后端？

**检查清单：**
- ✅ CORS 设置正确
- ✅ API 地址正确
- ✅ 后端服务正在运行
- ✅ 防火墙设置正确

### 3. 数据库连接失败？

**解决方案：**
- 使用 SQLite（无需额外配置）
- 检查文件权限
- 确保 `database.py` 正确初始化

## 📈 扩展功能

### 添加更多平台

1. 创建新的爬虫文件（如 `scraper_qidian.py`）
2. 在 `scraper_manager.py` 中注册
3. 在前端添加复选框选项

### 添加用户认证

```python
# 在 main.py 中添加
from fastapi.security import HTTPBearer

security = HTTPBearer()

@app.post("/api/search", dependencies=[Depends(security)])
async def search_novels(...):
    # 搜索逻辑
```

### 添加数据分析

```python
# 添加热门趋势分析
@app.get("/api/trends")
async def get_trends():
    # 返回搜索趋势数据
```

## 💰 成本控制

### 完全免费方案

- **后端**: Railway Free Plan ($0)
- **前端**: Vercel Free Plan ($0)
- **数据库**: SQLite ($0)
- **总成本**: $0/月

### 付费升级时机

- 日搜索量 > 1000 次
- 需要更多存储空间
- 需要更好的性能
- 需要多个用户访问

## 🎉 完成部署

部署完成后，你将拥有：

1. ✅ 全网言情小说搜索功能
2. ✅ 支持微博、小红书、豆瓣、晋江四大平台
3. ✅ 实时搜索进度显示
4. ✅ 智能缓存机制
5. ✅ 热门推荐功能
6. ✅ 完全免费的托管服务

开始享受你的言情小说搜索应用吧！📚✨

---

**技术支持：**
- GitHub Issues: [项目地址]
- 文档: [详细文档]
- 示例: [在线演示]