# 🚨 搜索失败问题解决方案

## 问题诊断

搜索失败通常由以下原因造成：

### 1. 后端服务未启动 ✅
**解决方案**: 运行以下命令启动后端
```bash
# 方法一：使用简化版（推荐测试）
cd backend
python main_simple.py

# 方法二：使用完整版
cd backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

### 2. 依赖包未安装 ✅
**解决方案**: 安装必要的依赖包
```bash
cd backend
pip install fastapi uvicorn sqlalchemy httpx beautifulsoup4 pydantic websockets aiosqlite
```

### 3. API 地址配置错误 ✅
**解决方案**: 检查前端配置的 API 地址
- 默认地址: `http://localhost:8000`
- 确保后端运行在 8000 端口

## 快速修复步骤

### 步骤 1: 运行诊断脚本
```bash
# Windows 用户
troubleshoot.bat

# 这将自动检查并修复常见问题
```

### 步骤 2: 使用简化版测试
```bash
cd backend
python main_simple.py
```

### 步骤 3: 打开测试界面
在浏览器中打开: `frontend/test.html`

这个测试界面包含：
- 🔌 连接测试按钮
- 🔍 搜索功能测试
- 📊 实时日志显示
- 🛠️ 一键故障排除

## 常见错误及解决

### 错误 1: "Network Error"
**原因**: 后端服务未启动
**解决**: 运行 `python backend/main_simple.py`

### 错误 2: "Connection Refused"
**原因**: 端口被占用或防火墙阻止
**解决**:
- 检查 8000 端口是否被占用
- 关闭防火墙或允许 Python 访问网络

### 错误 3: "Module Not Found"
**原因**: 依赖包未安装
**解决**: 运行 `pip install -r backend/requirements.txt`

## 测试流程

1. **启动简化版服务器**
   ```bash
   cd backend
   python main_simple.py
   ```

2. **验证服务运行**
   - 访问: http://localhost:8000
   - 应该看到: {"message":"言情小说搜索API..."}
   - 访问: http://localhost:8000/docs 查看 API 文档

3. **使用测试界面**
   - 打开 `frontend/test.html`
   - 点击 "测试连接" 按钮
   - 状态应显示 "已连接"

4. **测试搜索功能**
   - 输入关键词: "甜宠"
   - 点击 "搜索" 按钮
   - 应该看到搜索结果

## 手动验证

如果自动修复不工作，请手动验证：

### 检查 Python 环境
```bash
python --version  # 应该是 3.8+
```

### 检查依赖包
```bash
python -c "import fastapi; print(fastapi.__version__)"
python -c "import uvicorn; print(uvicorn.__version__)"
```

### 测试网络连接
```bash
curl http://localhost:8000/health
# 或在浏览器中访问 http://localhost:8000/health
```

## 临时解决方案

如果爬虫功能不工作，可以使用内置的模拟数据：

简化版服务器 (`main_simple.py`) 包含模拟数据，可以立即测试前端功能。

## 获取帮助

如果问题仍然存在：

1. 运行诊断脚本: `python backend/diagnose.py`
2. 查看日志输出
3. 检查浏览器控制台错误 (F12)
4. 确认防火墙设置

## 成功标志

当一切正常工作时，你应该看到：

- ✅ 后端服务启动信息
- ✅ 健康检查通过
- ✅ 前端显示 "已连接" 状态
- ✅ 搜索功能正常工作
- ✅ 可以看到搜索结果

现在开始使用 `troubleshoot.bat` 快速解决问题吧！