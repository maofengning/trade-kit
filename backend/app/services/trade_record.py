"""TradeRecord service - Business logic for trade record operations"""

import math
from datetime import date
from typing import Optional

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models import TradeDirection
from app.models.trade_record import TradeRecord
from app.schemas.trade_record import TradeRecordCreate, TradeRecordUpdate


class TradeRecordService:
    """Service for trade record CRUD operations"""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, data: TradeRecordCreate) -> TradeRecord:
        """Create a new trade record"""
        record = TradeRecord(
            trade_date=data.trade_date,
            trade_time=data.trade_time,
            direction=data.direction.value,
            stock_code=data.stock_code,
            stock_name=data.stock_name,
            price=data.price,
            quantity=data.quantity,
            commission=data.commission,
            stamp_tax=data.stamp_tax,
            transfer_fee=data.transfer_fee,
            remark=data.remark,
        )
        self.db.add(record)
        await self.db.commit()
        await self.db.refresh(record)
        return record

    async def get_by_id(self, record_id: int) -> Optional[TradeRecord]:
        """Get a trade record by ID"""
        result = await self.db.execute(
            select(TradeRecord).where(TradeRecord.id == record_id)
        )
        return result.scalar_one_or_none()

    async def list(
        self,
        page: int = 1,
        page_size: int = 10,
        direction: Optional[TradeDirection] = None,
        stock_code: Optional[str] = None,
        stock_name: Optional[str] = None,
        start_date: Optional[date] = None,
        end_date: Optional[date] = None,
    ) -> tuple[list[TradeRecord], int]:
        """
        List trade records with pagination and filters

        Returns:
            Tuple of (records list, total count)
        """
        # Build base query
        query = select(TradeRecord)

        # Apply filters
        if direction:
            query = query.where(TradeRecord.direction == direction.value)
        if stock_code:
            query = query.where(TradeRecord.stock_code.ilike(f"%{stock_code}%"))
        if stock_name:
            query = query.where(TradeRecord.stock_name.ilike(f"%{stock_name}%"))
        if start_date:
            query = query.where(TradeRecord.trade_date >= start_date)
        if end_date:
            query = query.where(TradeRecord.trade_date <= end_date)

        # Get total count
        count_query = select(func.count()).select_from(query.subquery())
        total_result = await self.db.execute(count_query)
        total = total_result.scalar() or 0

        # Apply pagination and sorting
        query = query.order_by(TradeRecord.trade_date.desc(), TradeRecord.trade_time.desc())
        offset = (page - 1) * page_size
        query = query.offset(offset).limit(page_size)

        # Execute query
        result = await self.db.execute(query)
        records = list(result.scalars().all())

        return records, total

    async def update(self, record_id: int, data: TradeRecordUpdate) -> Optional[TradeRecord]:
        """Update a trade record"""
        record = await self.get_by_id(record_id)
        if not record:
            return None

        update_data = data.model_dump(exclude_unset=True)

        # Convert direction enum to value if present
        if "direction" in update_data and update_data["direction"]:
            update_data["direction"] = update_data["direction"].value

        for field, value in update_data.items():
            setattr(record, field, value)

        await self.db.commit()
        await self.db.refresh(record)
        return record

    async def delete(self, record_id: int) -> bool:
        """Delete a trade record"""
        record = await self.get_by_id(record_id)
        if not record:
            return False

        await self.db.delete(record)
        await self.db.commit()
        return True

    @staticmethod
    def calculate_total_pages(total: int, page_size: int) -> int:
        """Calculate total pages for pagination"""
        if total == 0:
            return 1
        return math.ceil(total / page_size)