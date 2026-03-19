"""Unit tests for TradeRecordService"""

import pytest
from decimal import Decimal
from datetime import date, time

from app.models import TradeDirection
from app.schemas.trade_record import TradeRecordCreate, TradeRecordUpdate
from app.services.trade_record import TradeRecordService


class TestTradeRecordServiceCreate:
    """Tests for TradeRecordService.create method"""

    @pytest.mark.asyncio
    async def test_create_trade_record_success(self, db_session):
        """Test creating a trade record successfully"""
        service = TradeRecordService(db_session)

        data = TradeRecordCreate(
            trade_date=date(2026, 3, 20),
            trade_time=time(9, 30, 0),
            direction=TradeDirection.BUY,
            stock_code="600036",
            stock_name="招商银行",
            price=Decimal("35.50"),
            quantity=100,
        )

        record = await service.create(data)

        assert record.id is not None
        assert record.trade_date == date(2026, 3, 20)
        assert record.trade_time == time(9, 30, 0)
        assert record.direction == TradeDirection.BUY.value
        assert record.stock_code == "600036"
        assert record.stock_name == "招商银行"
        assert record.price == Decimal("35.50")
        assert record.quantity == 100

    @pytest.mark.asyncio
    async def test_create_trade_record_with_optional_fields(self, db_session):
        """Test creating a trade record with optional fields"""
        service = TradeRecordService(db_session)

        data = TradeRecordCreate(
            trade_date=date(2026, 3, 20),
            trade_time=time(9, 30, 0),
            direction=TradeDirection.SELL,
            stock_code="00700",
            stock_name="腾讯控股",
            price=Decimal("350.00"),
            quantity=200,
            commission=Decimal("10.00"),
            stamp_tax=Decimal("7.00"),
            transfer_fee=Decimal("0.70"),
            remark="短线套利",
        )

        record = await service.create(data)

        assert record.commission == Decimal("10.00")
        assert record.stamp_tax == Decimal("7.00")
        assert record.transfer_fee == Decimal("0.70")
        assert record.remark == "短线套利"


class TestTradeRecordServiceList:
    """Tests for TradeRecordService.list method"""

    @pytest.mark.asyncio
    async def test_list_trade_records_empty(self, db_session):
        """Test listing trade records when empty"""
        service = TradeRecordService(db_session)

        records, total = await service.list()

        assert records == []
        assert total == 0

    @pytest.mark.asyncio
    async def test_list_trade_records_with_data(self, db_session, sample_trade_record):
        """Test listing trade records with data"""
        service = TradeRecordService(db_session)

        records, total = await service.list()

        assert len(records) == 1
        assert total == 1
        assert records[0].id == sample_trade_record.id

    @pytest.mark.asyncio
    async def test_list_trade_records_with_direction_filter(self, db_session, sample_trade_record):
        """Test listing trade records with direction filter"""
        service = TradeRecordService(db_session)

        records, total = await service.list(direction=TradeDirection.BUY)

        assert len(records) == 1
        assert total == 1

    @pytest.mark.asyncio
    async def test_list_trade_records_pagination(self, db_session):
        """Test listing trade records with pagination"""
        service = TradeRecordService(db_session)

        # Create multiple records
        for i in range(15):
            data = TradeRecordCreate(
                trade_date=date(2026, 3, 20),
                trade_time=time(9, 30, 0),
                direction=TradeDirection.BUY,
                stock_code=f"6000{i:03d}",
                stock_name=f"股票{i}",
                price=Decimal("10.00"),
                quantity=100,
            )
            await service.create(data)

        # Test first page
        records, total = await service.list(page=1, page_size=10)
        assert len(records) == 10
        assert total == 15

        # Test second page
        records, total = await service.list(page=2, page_size=10)
        assert len(records) == 5
        assert total == 15


class TestTradeRecordServiceGetById:
    """Tests for TradeRecordService.get_by_id method"""

    @pytest.mark.asyncio
    async def test_get_by_id_success(self, db_session, sample_trade_record):
        """Test getting a trade record by ID"""
        service = TradeRecordService(db_session)

        record = await service.get_by_id(sample_trade_record.id)

        assert record is not None
        assert record.id == sample_trade_record.id
        assert record.stock_code == sample_trade_record.stock_code

    @pytest.mark.asyncio
    async def test_get_by_id_not_found(self, db_session):
        """Test getting a non-existent trade record"""
        service = TradeRecordService(db_session)

        record = await service.get_by_id(99999)

        assert record is None


class TestTradeRecordServiceUpdate:
    """Tests for TradeRecordService.update method"""

    @pytest.mark.asyncio
    async def test_update_trade_record_success(self, db_session, sample_trade_record):
        """Test updating a trade record successfully"""
        service = TradeRecordService(db_session)

        data = TradeRecordUpdate(
            quantity=200,
            remark="更新后的备注",
        )

        record = await service.update(sample_trade_record.id, data)

        assert record is not None
        assert record.quantity == 200
        assert record.remark == "更新后的备注"

    @pytest.mark.asyncio
    async def test_update_trade_record_not_found(self, db_session):
        """Test updating a non-existent trade record"""
        service = TradeRecordService(db_session)

        data = TradeRecordUpdate(quantity=200)

        record = await service.update(99999, data)

        assert record is None


class TestTradeRecordServiceDelete:
    """Tests for TradeRecordService.delete method"""

    @pytest.mark.asyncio
    async def test_delete_trade_record_success(self, db_session, sample_trade_record):
        """Test deleting a trade record successfully"""
        service = TradeRecordService(db_session)

        success = await service.delete(sample_trade_record.id)

        assert success is True

        # Verify record is deleted
        record = await service.get_by_id(sample_trade_record.id)
        assert record is None

    @pytest.mark.asyncio
    async def test_delete_trade_record_not_found(self, db_session):
        """Test deleting a non-existent trade record"""
        service = TradeRecordService(db_session)

        success = await service.delete(99999)

        assert success is False