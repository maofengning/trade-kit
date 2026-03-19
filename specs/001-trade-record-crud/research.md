# Research: 股票交易记录管理系统

**Feature**: 001-trade-record-crud
**Date**: 2026-03-20

## 技术决策

### 1. 后端框架选择

**Decision**: FastAPI

**Rationale**:
- 原生支持异步，性能优异
- 自动生成 Swagger/OpenAPI 文档，符合 API 契约优先原则
- Pydantic 集成，数据验证便捷
- 类型提示友好，配合 mypy 进行静态检查

**Alternatives Considered**:
- Flask: 同步框架，需要额外配置 Swagger，性能不如 FastAPI
- Django: 过于重量级，不适合简单的 CRUD 应用

### 2. 数据库选择

**Decision**: SQLite

**Rationale**:
- 宪章规定使用 SQLite
- 单用户本地部署场景，无需独立数据库服务器
- 零配置，文件存储便于备份和迁移
- SQLAlchemy ORM 支持，可无缝迁移到其他数据库

**Alternatives Considered**:
- PostgreSQL: 需要独立服务，增加部署复杂度
- MySQL: 同上

### 3. ORM 选择

**Decision**: SQLAlchemy 2.0+

**Rationale**:
- 宪章规定使用 SQLAlchemy
- Python 生态最成熟的 ORM
- 支持异步操作 (SQLAlchemy 2.0+)
- 与 FastAPI 集成良好

### 4. 前端框架选择

**Decision**: Vue 3 + Composition API

**Rationale**:
- 宪章规定使用 Vue 3
- Composition API 提供更好的代码组织和复用
- TypeScript 支持完善
- 生态活跃，社区支持好

### 5. UI 组件库选择

**Decision**: Element Plus

**Rationale**:
- 宪章规定使用 Element Plus
- Vue 3 专属组件库，兼容性好
- 丰富的表单、表格、弹窗组件，适合 CRUD 应用
- 完善的中文文档

### 6. 状态管理选择

**Decision**: Pinia

**Rationale**:
- Vue 3 官方推荐的状态管理库
- 比 Vuex 更轻量，TypeScript 支持更好
- Composition API 风格，与 Vue 3 一致

### 7. HTTP 客户端选择

**Decision**: Axios

**Rationale**:
- 宪章规定使用 Axios
- 拦截器支持，便于统一处理请求/响应
- 请求取消、超时设置等功能完善
- 广泛使用，问题解决方案丰富

## 架构模式

### 后端分层架构

```
API Layer (路由处理) → Service Layer (业务逻辑) → Model Layer (数据访问)
```

**Rationale**:
- 清晰的职责分离
- 便于单元测试
- 业务逻辑集中管理

### 前端架构

```
Views (页面) → Components (组件) → API Layer (接口调用) → Stores (状态管理)
```

**Rationale**:
- 组件复用性高
- 状态集中管理
- API 调用统一封装

## 数据验证策略

### 前端验证
- 使用 Element Plus 表单验证
- 即时反馈，提升用户体验
- 必填字段、格式、数值范围验证

### 后端验证
- 使用 Pydantic 模型验证
- 双重校验确保数据完整性
- 返回清晰的中文错误信息

## 分页方案

**Decision**: 基于偏移量的分页 (OFFSET/LIMIT)

**Rationale**:
- SQLite 原生支持
- 数据量 10 万条以内性能可接受
- 实现简单，前端 Element Plus 分页组件兼容

## 搜索筛选策略

**Decision**: 数据库层面过滤

**Rationale**:
- SQLAlchemy 支持动态查询构建
- 支持多条件组合筛选
- 模糊查询使用 LIKE 或 SQLite FTS (全文搜索)

## 错误处理策略

### 后端
- 统一异常处理中间件
- 标准化错误响应格式
- 日志记录

### 前端
- Axios 响应拦截器统一处理
- Element Plus Message 组件显示错误
- 友好的中文错误提示

## 最佳实践

### API 设计
- RESTful 风格
- 资源命名使用复数形式 (`/api/trade-records`)
- HTTP 方法语义正确 (GET/POST/PUT/DELETE)
- 统一响应格式

### 代码规范
- 后端: Black 格式化, Ruff 检查, mypy 类型检查
- 前端: ESLint + Prettier, TypeScript 严格模式

### 测试策略
- 后端: 单元测试 (pytest) + 集成测试 (pytest + TestClient)
- 前端: 组件测试 (Vitest) + E2E 测试 (Playwright)
- 测试覆盖率 ≥ 80%