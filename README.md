# 言情小说搜索系统

基于 FastAPI + Vue.js 的全网言情小说搜索应用，采用混合爬虫模式实现实时搜索。

## 功能特点

- 🔍 **多平台搜索**: 支持微博、小红书、豆瓣、晋江四大平台 ✨ 新增
- ⚡ **混合模式**: 缓存 + 实时爬虫，兼顾速度和实时性
- 🎯 **精准搜索**: 支持关键词、作者、情节三种搜索方式
- 💾 **智能缓存**: 热门搜索结果缓存，提高响应速度
- 🔄 **实时更新**: WebSocket 实时推送搜索进度
- 📊 **热度评分**: 根据搜索量和平台热度智能排序
- 💰 **免费部署**: 支持Railway、Vercel等免费云平台

## 技术栈

### 后端
- FastAPI - 现代化 Python Web 框架
- SQLAlchemy - ORM 数据库操作
- SQLite - 轻量级数据库
- httpx - 异步 HTTP 客户端
- BeautifulSoup4 - HTML 解析
- WebSocket - 实时通信

### 前端
- Vue.js 3 - 渐进式 JavaScript 框架
- Tailwind CSS - 实用优先的 CSS 框架
- Axios - HTTP 客户端

## 快速开始

### 1. 安装依赖

```bash
# 后端依赖
cd backend
pip install -r requirements.txt

# 前端无需安装依赖（使用 CDN）
```

### 2. 启动后端服务

```bash
cd backend
python main.py
```

后端将在 `http://localhost:8000` 启动

### 3. 打开前端页面

直接在浏览器中打开 `frontend/index.html` 文件

## 部署

### Railway 部署（推荐）

1. Fork 本项目到你的 GitHub
2. 在 Railway 中导入项目
3. 配置环境变量（如需要）
4. 自动部署完成

### Vercel 部署（前端）

1. 在 Vercel 中导入项目
2. 设置根目录为 `frontend`
3. 部署完成

### 手动部署

```bash
# 启动后端
cd backend
uvicorn main:app --host 0.0.0.0 --port 8000

# 前端可以部署到任何静态网站托管服务
```

## API 文档

启动后端服务后，访问 `http://localhost:8000/docs` 查看完整的 API 文档。

### 主要 API 端点

- `POST /api/search` - 搜索小说
- `GET /api/status/{search_id}` - 获取搜索状态
- `GET /api/novels/{novel_id}` - 获取小说详情
- `GET /api/popular` - 获取热门小说
- `WebSocket /ws/{search_id}` - 实时搜索状态

## 使用说明

1. **搜索小说**: 输入关键词，选择搜索类型和平台，点击"开始搜索"
2. **查看结果**: 系统会先返回缓存结果，同时后台爬取最新数据
3. **实时更新**: 通过 WebSocket 实时获取搜索进度
4. **热门推荐**: 点击"热门推荐"查看最受欢迎的小说

## 注意事项

1. **爬虫频率**: 已内置随机延迟和限流机制，避免被封
2. **数据准确性**: 数据来源于社交媒体平台，可能存在误差
3. **法律合规**: 仅供个人学习使用，请遵守相关平台的使用条款
4. **成本控制**: 免费部署方案有流量限制，适合个人使用

## 开发计划

- [x] 添加豆瓣读书搜索支持 ✅
- [x] 添加晋江文学城搜索支持 ✅
- [ ] 添加起点中文网等其他平台
- [ ] 实现用户收藏和阅读历史功能
- [ ] 添加高级搜索过滤器
- [ ] 优化爬虫反反爬机制
- [ ] 添加AI推荐算法
- [ ] 支持自定义书单创建

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！