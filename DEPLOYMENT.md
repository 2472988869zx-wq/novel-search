# 快速部署指南

## 本地开发部署

### Windows 用户
```bash
# 1. 双击运行启动脚本
start.bat

# 或者在命令行中
python -m pip install -r backend/requirements.txt
python backend/test_system.py  # 测试系统
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

### Linux/Mac 用户
```bash
# 1. 给启动脚本添加执行权限
chmod +x start.sh

# 2. 运行启动脚本
./start.sh

# 或者手动启动
pip install -r backend/requirements.txt
python backend/test_system.py  # 测试系统
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

### 访问应用
- 后端 API: http://localhost:8000
- API 文档: http://localhost:8000/docs
- 前端界面: 在浏览器中打开 `frontend/index.html`

## 免费云部署

### Railway 部署（推荐）

1. **准备代码**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **部署到 Railway**
   - 访问 https://railway.app/
   - 点击 "New Project"
   - 选择 "Deploy from GitHub repo"
   - 选择你的仓库
   - Railway 会自动检测 Python 项目并部署

3. **获取部署地址**
   - 部署完成后，Railway 会提供一个 URL
   - 类似: `https://your-app.railway.app`

### Vercel 部署（前端）

1. **部署前端**
   - 访问 https://vercel.com/
   - 点击 "New Project"
   - 导入你的 GitHub 仓库
   - 设置根目录为 `frontend`
   - 点击 "Deploy"

2. **修改前端配置**
   - 在 `frontend/index.html` 中
   - 将 API 地址从 `http://localhost:8000` 改为你的 Railway URL

### Render 部署

1. **创建 Render 账户**
   - 访问 https://render.com/
   - 注册并登录

2. **部署 Web Service**
   - 点击 "New +"
   - 选择 "Web Service"
   - 连接你的 GitHub 仓库
   - 配置如下:
     - **Environment**: Python 3
     - **Build Command**: `pip install -r backend/requirements.txt`
     - **Start Command**: `uvicorn backend.main:app --host 0.0.0.0 --port $PORT`

## Docker 部署

### 本地 Docker 运行
```bash
# 构建镜像
docker build -t novel-search .

# 运行容器
docker run -p 8000:8000 novel-search
```

### Docker Compose（推荐）
创建 `docker-compose.yml`:
```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./novels.db:/app/novels.db
    environment:
      - DATABASE_URL=sqlite:///./novels.db
```

运行:
```bash
docker-compose up -d
```

## 配置说明

### 环境变量
创建 `.env` 文件:
```bash
cp .env.example .env
```

主要配置项:
- `DATABASE_URL`: 数据库连接地址
- `API_PORT`: API 端口（默认 8000）
- `SCRAPER_DELAY_MIN`: 爬虫最小延迟秒数
- `SCRAPER_DELAY_MAX`: 爬虫最大延迟秒数

### 前端配置
修改 `frontend/index.html` 中的 API 地址:
```javascript
// 将这行
const response = await axios.post('http://localhost:8000/api/search', {

// 改为你的部署地址
const response = await axios.post('https://your-app.railway.app/api/search', {
```

## 常见问题

### 1. 爬虫被封怎么办？
- 增加延迟时间（修改环境变量）
- 使用代理 IP（需要修改代码）
- 降低爬取频率

### 2. 部署后无法访问？
- 检查防火墙设置
- 确认端口正确开放
- 查看部署日志

### 3. 前端连接后端失败？
- 检查 CORS 设置
- 确认 API 地址正确
- 查看浏览器控制台错误信息

## 成本估算

### 免费方案
- **Railway**: $5/月 免费额度
- **Vercel**: 无限静态网站托管
- **Render**: $5/月 免费额度
- **总成本**: $0/月（个人使用）

### 付费方案（如需更多资源）
- **Railway**: 从 $5/月 开始
- **Render**: 从 $7/月 开始
- **DigitalOcean**: 从 $4/月 开始

## 性能优化

1. **启用缓存**（已默认启用）
2. **使用 CDN** 加速前端
3. **数据库索引**（已自动创建）
4. **异步处理**（已实现）

## 监控和日志

- 查看 Railway 部署日志
- 使用 API 文档测试接口
- 监控数据库大小和性能

## 下一步

1. 运行测试确保系统正常
2. 根据需求调整配置
3. 部署到云平台
4. 开始使用！