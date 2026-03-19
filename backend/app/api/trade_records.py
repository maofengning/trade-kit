"""Trade records API routes"""

from datetime import date
from typing import Annotated, Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models import TradeDirection
from app.schemas.trade_record import (
    ErrorResponse,
    TradeRecordCreate,
    TradeRecordListResponse,
    TradeRecordResponse,
    TradeRecordUpdate,
)
from app.services.trade_record import TradeRecordService

router = APIRouter()


def get_trade_record_service(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> TradeRecordService:
    """Dependency to get TradeRecordService"""
    return TradeRecordService(db)


@router.post(
    "/trade-records",
    response_model=TradeRecordResponse,
    status_code=status.HTTP_201_CREATED,
    responses={
        201: {"description": "创建成功"},
        400: {"model": ErrorResponse, "description": "请求参数错误"},
        422: {"description": "数据验证失败"},
    },
    summary="创建交易记录",
    description="录入新的股票交易记录",
)
async def create_trade_record(
    data: TradeRecordCreate,
    service: Annotated[TradeRecordService, Depends(get_trade_record_service)],
) -> TradeRecordResponse:
    """Create a new trade record"""
    record = await service.create(data)
    return TradeRecordResponse.model_validate(record)


@router.get(
    "/trade-records",
    response_model=TradeRecordListResponse,
    responses={
        200: {"description": "成功返回交易记录列表"},
        400: {"model": ErrorResponse, "description": "请求参数错误"},
    },
    summary="获取交易记录列表",
    description="支持分页、筛选、排序",
)
async def list_trade_records(
    service: Annotated[TradeRecordService, Depends(get_trade_record_service)],
    page: Annotated[int, Query(ge=1, description="页码")] = 1,
    page_size: Annotated[int, Query(ge=1, le=100, description="每页数量")] = 10,
    direction: Annotated[Optional[TradeDirection], Query(description="交易方向")] = None,
    stock_code: Annotated[Optional[str], Query(max_length=20, description="股票代码")] = None,
    stock_name: Annotated[Optional[str], Query(max_length=50, description="股票名称")] = None,
    start_date: Annotated[Optional[date], Query(description="开始日期")] = None,
    end_date: Annotated[Optional[date], Query(description="结束日期")] = None,
) -> TradeRecordListResponse:
    """List trade records with pagination and filters"""
    records, total = await service.list(
        page=page,
        page_size=page_size,
        direction=direction,
        stock_code=stock_code,
        stock_name=stock_name,
        start_date=start_date,
        end_date=end_date,
    )

    return TradeRecordListResponse(
        items=[TradeRecordResponse.model_validate(r) for r in records],
        total=total,
        page=page,
        page_size=page_size,
        total_pages=service.calculate_total_pages(total, page_size),
    )


@router.get(
    "/trade-records/{record_id}",
    response_model=TradeRecordResponse,
    responses={
        200: {"description": "成功返回交易记录详情"},
        404: {"model": ErrorResponse, "description": "记录不存在"},
    },
    summary="获取单条交易记录",
    description="根据ID获取交易记录详情",
)
async def get_trade_record(
    record_id: int,
    service: Annotated[TradeRecordService, Depends(get_trade_record_service)],
) -> TradeRecordResponse:
    """Get a single trade record by ID"""
    record = await service.get_by_id(record_id)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "NotFoundError",
                "message": "交易记录不存在",
            },
        )
    return TradeRecordResponse.model_validate(record)


@router.put(
    "/trade-records/{record_id}",
    response_model=TradeRecordResponse,
    responses={
        200: {"description": "更新成功"},
        400: {"model": ErrorResponse, "description": "请求参数错误"},
        404: {"model": ErrorResponse, "description": "记录不存在"},
        422: {"description": "数据验证失败"},
    },
    summary="更新交易记录",
    description="修改已存在的交易记录",
)
async def update_trade_record(
    record_id: int,
    data: TradeRecordUpdate,
    service: Annotated[TradeRecordService, Depends(get_trade_record_service)],
) -> TradeRecordResponse:
    """Update a trade record"""
    record = await service.update(record_id, data)
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "NotFoundError",
                "message": "交易记录不存在",
            },
        )
    return TradeRecordResponse.model_validate(record)


@router.delete(
    "/trade-records/{record_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    responses={
        204: {"description": "删除成功"},
        404: {"model": ErrorResponse, "description": "记录不存在"},
    },
    summary="删除交易记录",
    description="删除指定的交易记录",
)
async def delete_trade_record(
    record_id: int,
    service: Annotated[TradeRecordService, Depends(get_trade_record_service)],
) -> None:
    """Delete a trade record"""
    success = await service.delete(record_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "error": "NotFoundError",
                "message": "交易记录不存在",
            },
        )