# 🚀 快速开始指南

## 5分钟启动你的言情小说搜索应用

### 第一步：安装依赖

```bash
# 进入后端目录
cd backend

# 安装Python依���
pip install fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv
```

### 第二步：启动后端服务

```bash
# 在 backend 目录下运行
python main.py

# 或者使用 uvicorn
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

后端将在 `http://localhost:8000` 启动

### 第三步：打开前端

直接在浏览器中打开 `frontend/index.html` 文件

### 第四步：开始搜索

1. 输入关键词（如"甜宠"、"霸道总裁"等）
2. 选择搜索类型（关键词/作者/情节）
3. 选择平台（微博、小红书、豆瓣、晋江）
4. 点击"开始搜索"

## 🎯 主要功能

### 1. 多平台搜索
- ✅ 微博：热门言情小说推荐
- ✅ 小红书：用户书评和推荐
- ✅ 豆瓣：专业书评和评分
- ✅ 晋江：原创言情小说

### 2. 三种搜索模式
- **关键词搜索**：书名、标签等
- **作者搜索**：按作者名查找
- **情节搜索**：按剧情内容查找

### 3. 智能推荐
- 自动生成推荐语
- 显示搜索量和评分
- 热门小说推荐

## 📱 API 接口

### 搜索小说
```http
POST /api/search
Content-Type: application/json

{
  "query": "甜宠",
  "query_type": "keyword",
  "platforms": ["weibo", "xiaohongshu", "douban", "jinjiang"],
  "use_cache": true
}
```

### 获取搜索状态
```http
GET /api/status/{search_id}
```

### 获取热门小说
```http
GET /api/popular?limit=10
```

### WebSocket 实时更新
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/{search_id}');
ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  console.log('搜索进度:', data);
};
```

## 🎨 界面预览

### 搜索界面
- 清晰的搜索表单
- 实时搜索状态显示
- 多平台选择功能

### 结果展示
- 卡片式布局
- 封面图片展示
- 评分和推荐语
- 原文链接跳转

## 🔧 常见问题

### 1. 端口被占用？
修改端口：
```bash
uvicorn main:app --host 0.0.0.0 --port 8001
```

### 2. 依赖安装失败？
使用国内镜像：
```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fastapi uvicorn sqlalchemy aiosqlite pydantic httpx beautifulsoup4 websockets python-dotenv
```

### 3. 爬虫没有结果？
- 检查网络连接
- 某些平台可能需要等待
- 尝试不同的关键词

## 🌟 免费云端部署

详细的部署指南请查看 [FREE_DEPLOYMENT_GUIDE.md](FREE_DEPLOYMENT_GUIDE.md)

快速部署：
1. 推送代码到 GitHub
2. 在 Railway.app 导入项目
3. 自动部署完成

## 📚 更多文档

- [完整部署指南](DEPLOYMENT.md)
- [免费部署详解](FREE_DEPLOYMENT_GUIDE.md)
- [API 文档](http://localhost:8000/docs) （启动后端后访问）

## 🎉 开始使用

现在你可以：
1. 搜索你喜欢的言情小说
2. 发现新的好书推荐
3. 查看热门小说排行
4. 多平台比较推荐

祝你阅读愉快！📖✨