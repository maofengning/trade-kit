"""Pydantic schemas for TradeRecord"""

from datetime import date, datetime, time
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models import TradeDirection


class TradeRecordBase(BaseModel):
    """Base schema for TradeRecord"""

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
    """Schema for creating a TradeRecord"""

    pass


class TradeRecordUpdate(BaseModel):
    """Schema for updating a TradeRecord"""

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
    """Schema for TradeRecord response"""

    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TradeRecordListResponse(BaseModel):
    """Schema for paginated TradeRecord list response"""

    items: list[TradeRecordResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


class ErrorResponse(BaseModel):
    """Schema for error response"""

    error: str
    message: str
    detail: Optional[str] = None


class ValidationErrorResponse(BaseModel):
    """Schema for validation error response"""

    error: str = "ValidationError"
    message: str = "数据验证失败"
    errors: list[dict[str, str]]