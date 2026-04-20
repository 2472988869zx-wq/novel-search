# 🚀 超简单！5分钟云端部署

## 🎯 目标
不需要本地安装任何依赖，直接把项目部署到云端！

---

## 📝 准备工作

### 需要的账户：
1. **GitHub账户** - 存放代码
   - 注册：https://github.com/signup
2. **Railway账户** - 部署后端
   - 注册：https://railway.app/
3. **Vercel账户** - 部署前端
   - 注册：https://vercel.com/

---

## ⚡ 快速部署（3步）

### 第1步：推送代码到GitHub

**双击运行：** `deploy_helper.bat`

**或手动执行：**
```bash
cd d:\fuxin\Git\novel-search
git init
git add .
git commit -m "Initial commit"
```

**然后在GitHub创建仓库：**
1. 访问：https://github.com/new
2. 仓库名：`novel-search`
3. 选择Public（公开）
4. 点击"Create repository"

**连接本地仓库到GitHub：**
```bash
git remote add origin https://github.com/你的用户名/novel-search.git
git branch -M main
git push -u origin main
```

### 第2步：部署后端（Railway）

1. **登录Railway**
   - 访问：https://railway.app/
   - 点击"Login with GitHub"

2. **创建项目**
   - 点击"New Project"
   - 选择"Deploy from GitHub repo"
   - 选择你的`novel-search`仓库
   - **重要**：设置Root Directory为`backend`

3. **开始部署**
   - 点击"Deploy"
   - 等待3-5分钟
   - 部署成功！获取后端地址（如：`https://novel-search.up.railway.app`）

### 第3步：部署前端（Vercel）

1. **登录Vercel**
   - 访问：https://vercel.com/
   - 点击"Login with GitHub"

2. **导入项目**
   - 点击"New Project"
   - 选择你的`novel-search`仓库
   - **重要**：设置Root Directory为`frontend`
   - 点击"Deploy"

3. **获取前端地址**
   - 部署成功！获取前端地址（如：`https://novel-search.vercel.app`）

---

## 🔗 连接前后端

### 修改前端API地址

**1. 在本地打开文件：** `frontend/index.html`

**2. 查找并替换：**
- 找到：`http://localhost:8000/api/search`
- 替换为：`https://你的后端地址.railway.app/api/search`

- 找到：`ws://localhost:8000/ws/`
- 替换为：`wss://你的后端地址.railway.app/ws/`

**3. 保存文件**

**4. 重新提交代码：**
```bash
cd d:\fuxin\Git\novel-search
git add frontend/index.html
git commit -m "Update API addresses"
git push
```

**Vercel会自动重新部署！**

---

## ✅ 测试你的应用

### 1. 测试后端
访问：`https://你的后端地址.railway.app/docs`
- 应该看到API文档

### 2. 测试前端
访问：`https://你的前端地址.vercel.app`
- 应该看到搜索界面
- 输入"甜宠"测试搜索

---

## 💰 费用说明

### 完全免费！
- **Railway**: $5/月免费额度（个人使用足够）
- **Vercel**: 无限免费静态网站托管
- **总成本**: $0/月

---

## 🎊 完成！

你现在拥有：
- ✅ 全网小说搜索系统
- ✅ 支持微博、小红书、豆瓣、晋江
- ✅ 免费云端托管
- ✅ 全球可访问

**开始搜索你喜欢的小说吧！** 📚✨

---

## 🆘 需要帮助？

- 详细指南：`CLOUD_DEPLOYMENT_GUIDE.md`
- Railway文档：https://docs.railway.app/
- Vercel文档：https://vercel.com/docs