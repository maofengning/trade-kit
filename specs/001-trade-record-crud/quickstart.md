# Quickstart: 股票交易记录管理系统

## 环境要求

- Python 3.11+
- Node.js 18+
- pnpm (推荐) 或 npm

## 快速启动

### 1. 后端启动

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/macOS
# venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 初始化数据库
alembic upgrade head

# 启动开发服务器
uvicorn app.main:app --reload --port 8000
```

后端服务将在 http://localhost:8000 启动

Swagger API 文档: http://localhost:8000/docs

### 2. 前端启动

```bash
# 进入前端目录
cd frontend

# 安装依赖
pnpm install
# 或 npm install

# 启动开发服务器
pnpm dev
# 或 npm run dev
```

前端服务将在 http://localhost:5173 启动

## 功能验证清单

### ✅ 新增交易记录

1. 打开 http://localhost:5173
2. 点击"新增记录"按钮
3. 填写交易信息：
   - 交易日期: 2026-03-20
   - 交易时间: 09:30:00
   - 交易方向: 买入
   - 股票代码: 600036
   - 股票名称: 招商银行
   - 成交价格: 35.50
   - 成交数量: 100
4. 点击"保存"
5. 验证: 显示"记录保存成功"，跳转至列表页，新记录出现在列表中

### ✅ 查询交易记录

1. 在列表页查看所有记录
2. 使用筛选条件：
   - 选择"买入"方向
   - 输入股票代码"600036"
   - 选择日期范围
3. 点击"查询"
4. 验证: 列表仅显示符合条件的记录

### ✅ 修改交易记录

1. 在列表页点击记录的"编辑"按钮
2. 修改字段内容（如成交数量改为 200）
3. 点击"保存修改"
4. 验证: 显示"记录修改成功"，列表中显示更新后的数据

### ✅ 删除交易记录

1. 在列表页点击记录的"删除"按钮
2. 确认弹窗显示"确定要删除该条股票交易记录吗？"
3. 点击"确定"
4. 验证: 显示"记录删除成功"，记录从列表中移除

## 测试验证

### 后端测试

```bash
cd backend
pytest                    # 运行所有测试
pytest --cov=app          # 运行测试并生成覆盖率报告
pytest tests/unit/        # 仅运行单元测试
pytest tests/integration/ # 仅运行集成测试
```

### 前端测试

```bash
cd frontend
pnpm test                 # 运行单元测试
pnpm test:e2e             # 运行 E2E 测试
```

## 常见问题

### Q: 后端启动失败，提示数据库错误？

A: 确保已运行数据库迁移:
```bash
alembic upgrade head
```

### Q: 前端无法连接后端 API？

A: 检查后端服务是否正常运行在 8000 端口，并确认前端 `.env` 文件中的 API 地址配置正确。

### Q: 如何重置数据库？

A: 删除 `backend/data/trade.db` 文件，然后重新运行迁移:
```bash
rm backend/data/trade.db
alembic upgrade head
```