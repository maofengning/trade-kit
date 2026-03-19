<!--
Sync Impact Report:
- Version change: 1.0.1 → 1.0.2 (PATCH - dependency management clarification)
- Modified principles: None (no structural changes)
- Added sections: None
- Removed sections: None
- Technology stack updates:
  - Backend: Added virtual environment requirement
  - Backend: Added uv as dependency management tool
- Templates requiring updates:
  ✅ plan-template.md - reviewed, no changes needed
  ✅ spec-template.md - reviewed, no changes needed
  ✅ tasks-template.md - reviewed, no changes needed
- Follow-up TODOs: None
-->

# Trade-Kit Constitution

## Core Principles

### I. 前后端分离架构

项目必须严格遵循前后端分离架构:

- 前端(Vue)和后端(Python)作为独立项目开发、测试和部署
- 前后端通过 RESTful API 或 WebSocket 进行通信
- API 契约优先:先定义 API 接口规范,再实现功能
- 前端代码位于 `frontend/` 目录,后端代码位于 `backend/` 目录
- 各端独立版本管理,通过 API 版本控制兼容性

### II. API 契约优先

所有前后端交互必须遵循契约优先原则:

- API 接口必须在实现前完成设计文档
- 使用 Swagger (OpenAPI) 规范定义 API
- 前后端各自按照契约独立开发,互不阻塞
- 契约变更需要评审并更新版本号
- 提供完整的 API 文档和示例

### III. 测试驱动开发 (NON-NEGOTIABLE)

测试优先原则强制执行:

- TDD 流程:编写测试 → 测试失败 → 编写实现 → 测试通过 → 重构
- 后端:使用 pytest 进行单元测试和集成测试
- 前端:使用 Vitest/Jest 进行组件测试和端到端测试
- 测试覆盖率要求:核心业务逻辑 ≥ 80%
- 所有 PR 必须包含相关测试用例

### IV. 代码质量与规范

代码质量标准:

- 后端遵循 PEP 8 规范,使用 Black 格式化,Ruff 检查
- 前端遵循 ESLint + Prettier 规范
- 类型提示:后端使用 Python Type Hints,前端使用 TypeScript
- 代码审查:所有代码变更必须经过 Code Review
- 提交信息遵循 Conventional Commits 规范

### V. 安全性要求

安全是第一优先级:

- 敏感信息(密钥、密码)禁止硬编码,使用环境变量
- 前端禁止存储敏感信息,所有认证由后端处理
- API 必须实现认证和授权机制
- 输入验证在前后端都要进行
- 定期更新依赖,修复安全漏洞

## Technology Stack

### 后端 (Backend)

- **语言**: Python 3.11+
- **框架**: FastAPI
- **数据库**: SQLite
- **ORM**: SQLAlchemy
- **API 文档**: Swagger (自动生成)
- **测试**: pytest + pytest-asyncio
- **代码规范**: Black + Ruff + mypy
- **虚拟环境**: 必须创建独立虚拟环境 (推荐使用 `.venv/`)
- **依赖管理**: 使用 uv 命令安装依赖

### 前端 (Frontend)

- **框架**: Vue 3 + Composition API
- **构建工具**: Vite
- **状态管理**: Pinia
- **路由**: Vue Router
- **UI 组件库**: Element Plus
- **HTTP 客户端**: Axios
- **测试**: Vitest + Vue Test Utils + Playwright
- **代码规范**: ESLint + Prettier
- **语言**: TypeScript

### 通用工具

- **版本控制**: Git
- **容器化**: Docker / Docker Compose
- **API 文档**: Swagger / OpenAPI
- **CI/CD**: GitHub Actions / GitLab CI

## Development Workflow

### 分支管理

- `main`: 生产环境分支,受保护
- `develop`: 开发主分支
- `feature/*`: 功能分支,从 develop 创建
- `hotfix/*`: 紧急修复分支,从 main 创建

### 开发流程

1. 从 develop 创建 feature 分支
2. 编写测试用例 (TDD)
3. 实现功能代码
4. 本地测试通过
5. 提交 PR,等待 Code Review
6. Review 通过后合并到 develop
7. 定期从 develop 发布到 main

### 质量门禁

- 所有测试必须通过
- 代码覆盖率达标
- 无高危安全漏洞
- Code Review 通过
- 构建成功

## Governance

本宪章作为项目开发的最高准则:

- 所有开发活动必须遵守本宪章规定
- 宪章修订需要团队讨论并达成共识
- 任何违反宪章的代码将被拒绝合并
- 复杂度增加必须有充分的理由和文档记录
- 使用 `.specify/memory/` 目录下的文档作为运行时开发指导

**Version**: 1.0.2 | **Ratified**: 2026-03-19 | **Last Amended**: 2026-03-20