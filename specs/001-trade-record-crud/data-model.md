# Data Model: 股票交易记录管理系统

**Feature**: 001-trade-record-crud
**Date**: 2026-03-20

## Entity Overview

```
┌─────────────────────────────────────────────────────────────┐
│                      TradeRecord                             │
│                      (交易记录)                               │
├─────────────────────────────────────────────────────────────┤
│ id: INTEGER (主键, 自增)                                     │
│ trade_date: DATE (交易日期, 必填)                            │
│ trade_time: TIME (交易时间, 必填)                            │
│ direction: ENUM (交易方向, 必填: buy/sell)                   │
│ stock_code: VARCHAR(20) (股票代码, 必填)                     │
│ stock_name: VARCHAR(50) (股票名称, 必填)                     │
│ price: DECIMAL(12,2) (成交价格, 必填)                        │
│ quantity: INTEGER (成交数量, 必填)                           │
│ commission: DECIMAL(12,2) (交易佣金, 可选)                   │
│ stamp_tax: DECIMAL(12,2) (印花税, 可选)                      │
│ transfer_fee: DECIMAL(12,2) (过户费, 可选)                   │
│ remark: VARCHAR(200) (备注, 可选)                            │
│ created_at: DATETIME (创建时间, 自动)                        │
│ updated_at: DATETIME (更新时间, 自动)                        │
└─────────────────────────────────────────────────────────────┘
```

## Entity Definitions

### TradeRecord (交易记录)

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | INTEGER | PRIMARY KEY, AUTO_INCREMENT | 唯一标识符 |
| trade_date | DATE | NOT NULL | 交易日期，格式 YYYY-MM-DD |
| trade_time | TIME | NOT NULL | 交易时间，格式 HH:MM:SS |
| direction | ENUM | NOT NULL, CHECK IN ('buy', 'sell') | 交易方向：买入/卖出 |
| stock_code | VARCHAR(20) | NOT NULL | 股票代码，如 600036、00700 |
| stock_name | VARCHAR(50) | NOT NULL | 股票名称，如 招商银行 |
| price | DECIMAL(12,2) | NOT NULL, CHECK > 0 | 成交价格，大于0，保留2位小数 |
| quantity | INTEGER | NOT NULL, CHECK > 0 | 成交数量，大于0的整数 |
| commission | DECIMAL(12,2) | NULLABLE | 交易佣金 |
| stamp_tax | DECIMAL(12,2) | NULLABLE | 印花税 |
| transfer_fee | DECIMAL(12,2) | NULLABLE | 过户费 |
| remark | VARCHAR(200) | NULLABLE | 备注信息 |
| created_at | DATETIME | NOT NULL, DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | DATETIME | NOT NULL, DEFAULT CURRENT_TIMESTAMP | 更新时间 |

## Validation Rules

### 创建/更新验证

| Field | Validation | Error Message |
|-------|------------|---------------|
| trade_date | 非空，有效日期格式 | "请选择交易日期" |
| trade_time | 非空，有效时间格式 | "请选择交易时间" |
| direction | 非空，值为 "buy" 或 "sell" | "请选择交易方向" |
| stock_code | 非空，长度 ≤ 20 | "请填写股票代码" / "股票代码不能超过20个字符" |
| stock_name | 非空，长度 ≤ 50 | "请填写股票名称" / "股票名称不能超过50个字符" |
| price | 非空，数字，> 0，≤ 9999999999.99 | "请填写成交价格" / "请输入大于0的数值" |
| quantity | 非空，整数，> 0 | "请填写成交数量" / "请输入大于0的整数" |
| commission | 数字，≥ 0 | "请输入有效的佣金金额" |
| stamp_tax | 数字，≥ 0 | "请输入有效的印花税金额" |
| transfer_fee | 数字，≥ 0 | "请输入有效的过户费金额" |
| remark | 长度 ≤ 200 | "备注不能超过200个字符" |

## Indexes

| Index Name | Fields | Type | Purpose |
|------------|--------|------|---------|
| idx_trade_date | trade_date | DESC | 按日期倒序查询（默认排序） |
| idx_stock_code | stock_code | ASC | 按股票代码筛选 |
| idx_stock_name | stock_name | ASC | 按股票名称模糊查询 |
| idx_direction | direction | ASC | 按交易方向筛选 |

## State Transitions

交易记录为简单 CRUD，无状态转换。

```
[不存在] --创建--> [存在]
[存在] --修改--> [存在]
[存在] --删除--> [不存在]
```

## SQLAlchemy Model Definition

```python
from datetime import date, time, datetime
from decimal import Decimal
from enum import Enum
from sqlalchemy import String, Integer, Numeric, Date, Time, DateTime, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base


class TradeDirection(str, Enum):
    BUY = "buy"
    SELL = "sell"


class TradeRecord(Base):
    __tablename__ = "trade_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    trade_date: Mapped[date] = mapped_column(Date, nullable=False, index=True)
    trade_time: Mapped[time] = mapped_column(Time, nullable=False)
    direction: Mapped[TradeDirection] = mapped_column(
        SQLEnum(TradeDirection), nullable=False, index=True
    )
    stock_code: Mapped[str] = mapped_column(String(20), nullable=False, index=True)
    stock_name: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    price: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    commission: Mapped[Decimal | None] = mapped_column(Numeric(12, 2), nullable=True)
    stamp_tax: Mapped[Decimal | None] = mapped_column(Numeric(12, 2), nullable=True)
    transfer_fee: Mapped[Decimal | None] = mapped_column(Numeric(12, 2), nullable=True)
    remark: Mapped[str | None] = mapped_column(String(200), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow
    )
```

## Pydantic Schemas

```python
from datetime import date, time, datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, Field, field_validator


class TradeDirection(str, Enum):
    BUY = "buy"
    SELL = "sell"


class TradeRecordBase(BaseModel):
    trade_date: date = Field(..., description="交易日期")
    trade_time: time = Field(..., description="交易时间")
    direction: TradeDirection = Field(..., description="交易方向")
    stock_code: str = Field(..., max_length=20, description="股票代码")
    stock_name: str = Field(..., max_length=50, description="股票名称")
    price: Decimal = Field(..., gt=0, description="成交价格")
    quantity: int = Field(..., gt=0, description="成交数量")
    commission: Optional[Decimal] = Field(None, ge=0, description="交易佣金")
    stamp_tax: Optional[Decimal] = Field(None, ge=0, description="印花税")
    transfer_fee: Optional[Decimal] = Field(None, ge=0, description="过户费")
    remark: Optional[str] = Field(None, max_length=200, description="备注")


class TradeRecordCreate(TradeRecordBase):
    pass


class TradeRecordUpdate(BaseModel):
    trade_date: Optional[date] = None
    trade_time: Optional[time] = None
    direction: Optional[TradeDirection] = None
    stock_code: Optional[str] = Field(None, max_length=20)
    stock_name: Optional[str] = Field(None, max_length=50)
    price: Optional[Decimal] = Field(None, gt=0)
    quantity: Optional[int] = Field(None, gt=0)
    commission: Optional[Decimal] = Field(None, ge=0)
    stamp_tax: Optional[Decimal] = Field(None, ge=0)
    transfer_fee: Optional[Decimal] = Field(None, ge=0)
    remark: Optional[str] = Field(None, max_length=200)


class TradeRecordResponse(TradeRecordBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TradeRecordListResponse(BaseModel):
    items: list[TradeRecordResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
```