# 🚀 快速开始指南

## 5分钟快速部署

### 步骤 1: 测试系统
```bash
# Windows 用户
start.bat

# Linux/Mac 用户
chmod +x start.sh
./start.sh
```

### 步骤 2: 验证功能
- 打开浏览器访问: http://localhost:8000/docs
- 查看 API 文档和测试接口

### 步骤 3: 使用前端界面
- 在浏览器中打开 `frontend/index.html`
- 开始搜索你喜欢的言情小说！

## 功能演示

### 1. 搜索小说
```
输入: "霸道总裁"
类型: 关键词
平台: 微博 + 小红书
```

### 2. 按作者搜索
```
输入: "顾漫"
类型: 作者
平台: 全选
```

### 3. 按情节搜索
```
输入: "甜宠 宫廷"
类型: 情节
平台: 微博
```

## 主要特性

### 🔄 混合搜索模式
- **缓存优先**: 热门搜索秒级响应
- **实时爬取**: 最新数据异步获取
- **WebSocket**: 实时进度推送

### 📊 智能排序
- 热度评分
- 搜索计数
- 时间排序

### 🎯 多平台支持
- 微博热搜
- 小红书推荐
- 更多平台开发中...

## API 快速参考

### 搜索小说
```bash
POST /api/search
{
  "query": "甜宠",
  "query_type": "keyword",
  "platforms": ["weibo", "xiaohongshu"],
  "use_cache": true
}
```

### 获取状态
```bash
GET /api/status/{search_id}
```

### 热门推荐
```bash
GET /api/popular?limit=10
```

## 故障排除

### 问题 1: 爬虫无结果
**解决方案**: 这是正常的，可能是：
- 平台反爬虫机制（等待后重试）
- 网络连接问题
- 关键词过于冷门

### 问题 2: 前端无法连接后端
**解决方案**:
1. 确认后端已启动 (http://localhost:8000)
2. 检查浏览器控制台错误信息
3. 确认 API 地址配置正确

### 问题 3: 数据库错误
**解决方案**:
```bash
# 删除现有数据库
rm novels.db

# 重新初始化
python -c "from backend.database import init_db; init_db()"
```

## 部署到云端

### Railway 部署 (推荐)
1. 推送代码到 GitHub
2. 在 Railway 导入项目
3. 自动部署完成

### Vercel 前端部署
1. 在 Vercel 导入项目
2. 设置根目录为 `frontend`
3. 修改 API 地址为云端地址

## 开发计划

- [ ] 添加更多数据源
- [ ] 实现用户收藏功能
- [ ] 优化推荐算法
- [ ] 添加评分系统

## 技术支持

如有问题，请查看：
- [完整文档](README.md)
- [部署指南](DEPLOYMENT.md)
- [API 文档](http://localhost:8000/docs)

## 贡献

欢迎提交 Issue 和 Pull Request！