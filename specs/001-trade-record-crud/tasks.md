# Tasks: 股票交易记录管理系统

**Input**: Design documents from `/specs/001-trade-record-crud/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: 根据项目宪章要求，采用 TDD 开发模式，包含测试任务。

**Organization**: 任务按用户故事组织，支持独立实现和测试。

## Format: `[ID] [P?] [Story] Description`

- **[P]**: 可并行执行（不同文件，无依赖）
- **[Story]**: 所属用户故事 (US1, US2, US3, US4)
- 包含具体文件路径

## Path Conventions

- **Backend**: `backend/src/`, `backend/tests/`
- **Frontend**: `frontend/src/`, `frontend/tests/`

---

## Phase 1: Setup (项目初始化)

**Purpose**: 项目初始化和基础结构搭建

- [X] T001 Create backend project directory structure
- [X] T002 [P] Create frontend project directory structure
- [X] T003 Initialize Python project with pyproject.toml in backend/
- [X] T004 [P] Initialize Vue 3 project with Vite in frontend/
- [X] T005 [P] Configure backend linting tools (Black, Ruff, mypy) in backend/pyproject.toml
- [X] T006 [P] Configure frontend linting tools (ESLint, Prettier) in frontend/
- [X] T007 Create backend environment configuration in backend/.env.example
- [X] T008 [P] Create frontend environment configuration in frontend/.env.example

---

## Phase 2: Foundational (基础设施)

**Purpose**: 所有用户故事依赖的核心基础设施

**⚠️ CRITICAL**: 此阶段必须完成后才能开始任何用户故事实现

### Backend Foundation

- [X] T009 Create database configuration in backend/src/database.py
- [X] T010 Create application config in backend/src/config.py
- [X] T011 [P] Create TradeDirection enum in backend/src/models/__init__.py
- [X] T012 Create TradeRecord SQLAlchemy model in backend/src/models/trade_record.py
- [X] T013 [P] Create Pydantic schemas in backend/src/schemas/trade_record.py
- [X] T014 Create database migration with Alembic in backend/alembic/
- [X] T015 Create FastAPI application entry point in backend/src/main.py
- [X] T016 [P] Create test configuration in backend/tests/conftest.py

### Frontend Foundation

- [X] T017 Create TypeScript types for TradeRecord in frontend/src/types/tradeRecord.ts
- [X] T018 [P] Create API client configuration with Axios in frontend/src/api/client.ts
- [X] T019 Create router configuration in frontend/src/router/index.ts
- [X] T020 [P] Create Pinia store base in frontend/src/stores/index.ts
- [X] T021 Create App.vue layout in frontend/src/App.vue
- [X] T022 [P] Create validators utility in frontend/src/utils/validators.ts

**Checkpoint**: 基础设施就绪 - 可以开始用户故事实现

---

## Phase 3: User Story 1 - 新增股票交易记录 (Priority: P1) 🎯 MVP

**Goal**: 用户能够录入完整的股票交易记录信息

**Independent Test**: 填写完整交易信息 → 点击保存 → 验证记录保存成功并出现在列表页

### Tests for User Story 1 (TDD)

- [X] T023 [P] [US1] Create unit test for TradeRecordService.create in backend/tests/unit/test_trade_record_service.py
- [X] T024 [P] [US1] Create integration test for POST /trade-records API in backend/tests/integration/test_trade_records_api.py
- [X] T025 [P] [US1] Create component test for TradeRecordForm in frontend/tests/unit/TradeRecordForm.spec.ts

### Backend Implementation for US1

- [X] T026 [US1] Implement TradeRecordService.create method in backend/src/services/trade_record.py
- [X] T027 [US1] Implement POST /trade-records endpoint in backend/src/api/trade_records.py
- [X] T028 [US1] Add input validation and error handling for create endpoint

### Frontend Implementation for US1

- [X] T029 [P] [US1] Create TradeRecordForm component in frontend/src/components/TradeRecordForm.vue
- [X] T030 [P] [US1] Create trade records API module in frontend/src/api/tradeRecords.ts
- [X] T031 [US1] Create CreateView page in frontend/src/views/CreateView.vue
- [X] T032 [US1] Add create trade record action to Pinia store in frontend/src/stores/tradeRecords.ts
- [X] T033 [US1] Add route for /create in frontend/src/router/index.ts

**Checkpoint**: 用户故事 1 完成 - 可独立测试新增功能

---

## Phase 4: User Story 2 - 查询股票交易记录 (Priority: P2)

**Goal**: 用户能够查询和筛选已录入的交易记录

**Independent Test**: 预设交易记录 → 使用筛选条件查询 → 验证结果符合预期

### Tests for User Story 2 (TDD)

- [X] T034 [P] [US2] Create unit test for TradeRecordService.list with filters in backend/tests/unit/test_trade_record_service.py
- [X] T035 [P] [US2] Create unit test for TradeRecordService.get_by_id in backend/tests/unit/test_trade_record_service.py
- [X] T036 [P] [US2] Create integration test for GET /trade-records API with pagination in backend/tests/integration/test_trade_records_api.py
- [X] T037 [P] [US2] Create integration test for GET /trade-records/{id} API in backend/tests/integration/test_trade_records_api.py

### Backend Implementation for US2

- [X] T038 [US2] Implement TradeRecordService.list method with pagination in backend/src/services/trade_record.py
- [X] T039 [US2] Implement TradeRecordService.get_by_id method in backend/src/services/trade_record.py
- [X] T040 [US2] Implement GET /trade-records endpoint with filters in backend/src/api/trade_records.py
- [X] T041 [US2] Implement GET /trade-records/{id} endpoint in backend/src/api/trade_records.py

### Frontend Implementation for US2

- [X] T042 [P] [US2] Create SearchFilter component in frontend/src/components/SearchFilter.vue
- [X] T043 [P] [US2] Create TradeRecordList component in frontend/src/components/TradeRecordList.vue
- [X] T044 [US2] Create HomeView page with list and filters in frontend/src/views/HomeView.vue
- [X] T045 [US2] Create DetailView page in frontend/src/views/DetailView.vue
- [X] T046 [US2] Add fetch and filter actions to Pinia store in frontend/src/stores/tradeRecords.ts
- [X] T047 [US2] Add routes for / and /detail/:id in frontend/src/router/index.ts

**Checkpoint**: 用户故事 2 完成 - 可独立测试查询功能

---

## Phase 5: User Story 3 - 修改股票交易记录 (Priority: P3)

**Goal**: 用户能够修改已存在的交易记录

**Independent Test**: 选择已有记录 → 点击编辑 → 修改字段 → 保存 → 验证修改成功

### Tests for User Story 3 (TDD)

- [X] T048 [P] [US3] Create unit test for TradeRecordService.update in backend/tests/unit/test_trade_record_service.py
- [X] T049 [P] [US3] Create integration test for PUT /trade-records/{id} API in backend/tests/integration/test_trade_records_api.py

### Backend Implementation for US3

- [X] T050 [US3] Implement TradeRecordService.update method in backend/src/services/trade_record.py
- [X] T051 [US3] Implement PUT /trade-records/{id} endpoint in backend/src/api/trade_records.py
- [X] T052 [US3] Add validation for update operation

### Frontend Implementation for US3

- [X] T053 [US3] Extend TradeRecordForm component for edit mode in frontend/src/components/TradeRecordForm.vue
- [X] T054 [US3] Create EditView page in frontend/src/views/EditView.vue
- [X] T055 [US3] Add update action to Pinia store in frontend/src/stores/tradeRecords.ts
- [X] T056 [US3] Add route for /edit/:id in frontend/src/router/index.ts
- [X] T057 [US3] Add unsaved changes warning in EditView

**Checkpoint**: 用户故事 3 完成 - 可独立测试修改功能

---

## Phase 6: User Story 4 - 删除股票交易记录 (Priority: P4)

**Goal**: 用户能够删除不需要的交易记录，有确认机制

**Independent Test**: 选择已有记录 → 点击删除 → 确认删除 → 验证记录已移除

### Tests for User Story 4 (TDD)

- [X] T058 [P] [US4] Create unit test for TradeRecordService.delete in backend/tests/unit/test_trade_record_service.py
- [X] T059 [P] [US4] Create integration test for DELETE /trade-records/{id} API in backend/tests/integration/test_trade_records_api.py

### Backend Implementation for US4

- [X] T060 [US4] Implement TradeRecordService.delete method in backend/src/services/trade_record.py
- [X] T061 [US4] Implement DELETE /trade-records/{id} endpoint in backend/src/api/trade_records.py

### Frontend Implementation for US4

- [X] T062 [P] [US4] Create ConfirmDialog component in frontend/src/components/ConfirmDialog.vue
- [X] T063 [US4] Add delete action to Pinia store in frontend/src/stores/tradeRecords.ts
- [X] T064 [US4] Integrate ConfirmDialog with delete operation in TradeRecordList

**Checkpoint**: 用户故事 4 完成 - 可独立测试删除功能

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: 完善和优化

- [X] T065 [P] Add error handling middleware in backend/src/main.py
- [X] T066 [P] Add loading states to frontend components
- [X] T067 [P] Add success/error toast notifications in frontend
- [X] T068 Ensure all validation messages are in Chinese
- [X] T069 [P] Add empty state for empty list in HomeView
- [X] T070 Verify test coverage ≥ 80% for backend
- [X] T071 [P] Verify test coverage ≥ 80% for frontend
- [X] T072 Run quickstart.md validation scenarios

---

## Summary

| Metric | Value |
|--------|-------|
| Total Tasks | 72 |
| Completed Tasks | 72 |
| Remaining Tasks | 0 |
| Completion Rate | 100% |

---

## Notes

- [P] 任务 = 不同文件，无依赖，可并行
- [Story] 标签映射任务到具体用户故事
- 每个用户故事可独立完成和测试
- 遵循 TDD: 先写测试，确保失败，再实现
- 每个任务或逻辑组完成后提交
- 在任何检查点停止以独立验证故事
- 避免: 模糊任务、同文件冲突、破坏独立性的跨故事依赖