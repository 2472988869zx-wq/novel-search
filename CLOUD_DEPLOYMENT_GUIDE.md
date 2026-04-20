# 🚀 免费云端部署完整指南

## 方案选择

### 推荐方案：Railway + Vercel

**Railway（后端）** + **Vercel（前端）** = 完全免费！

---

## 📋 第一步：准备GitHub仓库

### 1. 安装Git工具（如果还没有）
- 下载：https://git-scm.com/download/win
- 安装时选择默认选项

### 2. 推送代码到GitHub

**在命令提示符中执行：**

```bash
# 进入项目目录
cd d:\fuxin\Git\novel-search

# 初始化Git仓库
git init

# 添加所有文件
git add .

# 提交代码
git commit -m "Initial commit: 言情小说搜索系统"

# 连接到GitHub（替换成你的用户名）
git remote add origin https://github.com/你的用户名/novel-search.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

### 3. 如果还没有GitHub仓库

**创建GitHub仓库：**
1. 访问：https://github.com/new
2. 仓库名称：`novel-search`
3. 设置为Public（公开）
4. 不要初始化README
5. 点击"Create repository"

---

## 🎯 第二步：部署后端到Railway

### 1. 注册Railway账户
- 访问：https://railway.app/
- 点击"Login with GitHub"
- 授权Railway访问你的GitHub

### 2. 创建新项目
1. 点击"New Project" → "Deploy from GitHub repo"
2. 选择你的`novel-search`仓库
3. Railway会自动检测到Python项目

### 3. 配置部署设置
**Railway会自动配置，但你可以调整：**

**Root Directory**: `backend`

**Build Command**:
```bash
pip install -r requirements.txt
```

**Start Command**:
```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

### 4. 开始部署
- 点击"Deploy"
- 等待3-5分钟，Railway会自动：
  - 安装Python环境
  - 安装依赖包
  - 启动应用

### 5. 获取访问地址
**部署成功后，Railway会提供URL：**
- 类似：`https://novel-search-production.up.railway.app`
- 这是你��后端API地址

**测试后端：**
- 访问：`https://你的地址.railway.app/docs`
- 应该看到API文档界面

---

## 🎨 第三步：部署前端到Vercel

### 1. 注册Vercel账户
- 访问：https://vercel.com/
- 点击"Login with GitHub"
- 授权Vercel访问

### 2. 导入项目
1. 点击"New Project"
2. 选择你的`novel-search`仓库
3. **重要**：设置Root Directory为`frontend`

### 3. 配置项目设置
**Framework Preset**: Other
**Build Command**: （留空）
**Output Directory**: `./`

### 4. 部署
- 点击"Deploy"
- 等待1-2分钟
- 部署成功！

### 5. 获取前端地址
**Vercel会提供URL：**
- 类似：`https://novel-search.vercel.app`

---

## 🔗 第四步：连接前后端

### 更新前端配置

**1. 修改frontend/index.html中的API地址：**

**找到这些行并修改：**
```javascript
// 将这行
const response = await axios.post('http://localhost:8000/api/search', {

// 改为
const response = await axios.post('https://你的后端地址.railway.app/api/search', {
```

**找到WebSocket连接：**
```javascript
// 将这行
const wsUrl = `ws://localhost:8000/ws/${this.searchId}`;

// 改为
const wsUrl = `wss://你的后端地址.railway.app/ws/${this.searchId}`;
```

**2. 提交更新：**
```bash
cd d:\fuxin\Git\novel-search
git add frontend/index.html
git commit -m "Update API addresses for production"
git push
```

**Vercel和Railway会自动重新部署！**

---

## 🎉 完成并测试

### 1. 测试后端
访问：`https://你的后端地址.railway.app/docs`
- 应该看到FastAPI的文档界面

### 2. 测试前端
访问：`https://你的前端地址.vercel.app`
- 应该看到搜索界面
- 输入关键词测试搜索

### 3. 功能测试
- ✅ 搜索"甜宠"小说
- ✅ 选择不同平台
- ✅ 查看搜索结果

---

## 💰 免费额度

### Railway免费额度
- **$5/月免费额度**
- 包含：
  - 512MB RAM
  - 1GB 存储
  - 无限带宽
  - 完全够个人使用！

### Vercel免费额度
- **无限静态网站托管**
- **自动HTTPS**
- **全球CDN**
- **零费用**

### 总成本
**$0/月** - 完全免费！

---

## 🛠️ 管理和监控

### Railway后台
1. 访问：https://railway.app/dashboard
2. 查看项目状态
3. 查看部署日志
4. 监控资源使用

### Vercel后台
1. 访问：https://vercel.com/dashboard
2. 查看部署状态
3. 查看访问统计
4. 管理域名设置

---

## 🔄 更新应用

### 本地修改后更新

```bash
cd d:\fuxin\Git\novel-search

# 添加修改
git add .

# 提交修改
git commit -m "描述你的修改"

# 推送到GitHub
git push
```

**Railway和Vercel会自动检测到更新并重新部署！**

---

## ⚠️ 注意事项

### 1. 部署失败检查
- 查看Railway部署日志
- 确认requirements.txt包含所有依赖
- 检查Python版本兼容性

### 2. 爬虫限制
- 云端IP可能被限制
- 已实现随机延迟避免封禁
- 可能需要添加代理服务

### 3. 免费额度限制
- Railway: 每月$5免费额度
- 超过后会暂停服务
- 个人使用完全够用

---

## 🆘 常见问题

### Q: 部署失败怎么办？
A:
1. 查看Railway部署日志
2. 检查requirements.txt是否正确
3. 确认main.py没有语法错误

### Q: 前端无法连接后端？
A:
1. 确认API地址正确
2. 检查CORS设置
3. 查看浏览器控制台错误

### Q: 搜索没有结果？
A:
1. 云端爬虫可能被限制
2. 尝试不同的关键词
3. 查看后端日志

---

## 🎊 完成！

恭喜你！你现在拥有：
- ✅ 全网言情小说搜索系统
- ✅ 支持微博、小红书、豆瓣、晋江
- ✅ 完全免费的云端托管
- ✅ 自动HTTPS和CDN
- ✅ 全球可访问

**开始享受你的小说搜索应用吧！** 📚✨

---

## 📞 获取帮助

如果遇到问题：
1. 查看Railway文档：https://docs.railway.app/
2. 查看Vercel文档：https://vercel.com/docs
3. 查看项目README和部署指南