"""Integration tests for Trade Records API"""

import pytest
from decimal import Decimal
from datetime import date, time

from app.models import TradeDirection


class TestCreateTradeRecordAPI:
    """Tests for POST /trade-records endpoint"""

    @pytest.mark.asyncio
    async def test_create_trade_record_success(self, client):
        """Test creating a trade record successfully"""
        response = await client.post(
            "/api/trade-records",
            json={
                "trade_date": "2026-03-20",
                "trade_time": "09:30:00",
                "direction": "buy",
                "stock_code": "600036",
                "stock_name": "招商银行",
                "price": 35.50,
                "quantity": 100,
            },
        )

        assert response.status_code == 201
        data = response.json()
        assert data["stock_code"] == "600036"
        assert data["stock_name"] == "招商银行"
        assert data["price"] == 35.50
        assert data["quantity"] == 100

    @pytest.mark.asyncio
    async def test_create_trade_record_with_validation_error(self, client):
        """Test creating a trade record with validation error"""
        response = await client.post(
            "/api/trade-records",
            json={
                "trade_date": "2026-03-20",
                "trade_time": "09:30:00",
                "direction": "buy",
                "stock_code": "",  # Empty stock code
                "stock_name": "招商银行",
                "price": -10,  # Negative price
                "quantity": 0,  # Zero quantity
            },
        )

        assert response.status_code == 422


class TestListTradeRecordsAPI:
    """Tests for GET /trade-records endpoint"""

    @pytest.mark.asyncio
    async def test_list_trade_records_empty(self, client):
        """Test listing trade records when empty"""
        response = await client.get("/api/trade-records")

        assert response.status_code == 200
        data = response.json()
        assert data["items"] == []
        assert data["total"] == 0
        assert data["page"] == 1
        assert data["page_size"] == 10

    @pytest.mark.asyncio
    async def test_list_trade_records_with_data(self, client, sample_trade_record):
        """Test listing trade records with data"""
        response = await client.get("/api/trade-records")

        assert response.status_code == 200
        data = response.json()
        assert len(data["items"]) == 1
        assert data["total"] == 1

    @pytest.mark.asyncio
    async def test_list_trade_records_with_filters(self, client, sample_trade_record):
        """Test listing trade records with filters"""
        response = await client.get(
            "/api/trade-records",
            params={
                "direction": "buy",
                "stock_code": "600036",
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert len(data["items"]) == 1

    @pytest.mark.asyncio
    async def test_list_trade_records_pagination(self, client):
        """Test listing trade records with pagination"""
        # Create multiple records
        for i in range(15):
            await client.post(
                "/api/trade-records",
                json={
                    "trade_date": "2026-03-20",
                    "trade_time": "09:30:00",
                    "direction": "buy",
                    "stock_code": f"6000{i:03d}",
                    "stock_name": f"股票{i}",
                    "price": 10.00,
                    "quantity": 100,
                },
            )

        response = await client.get("/api/trade-records", params={"page": 2, "page_size": 10})

        assert response.status_code == 200
        data = response.json()
        assert len(data["items"]) == 5
        assert data["total"] == 15


class TestGetTradeRecordAPI:
    """Tests for GET /trade-records/{id} endpoint"""

    @pytest.mark.asyncio
    async def test_get_trade_record_success(self, client, sample_trade_record):
        """Test getting a trade record by ID"""
        response = await client.get(f"/api/trade-records/{sample_trade_record.id}")

        assert response.status_code == 200
        data = response.json()
        assert data["id"] == sample_trade_record.id
        assert data["stock_code"] == sample_trade_record.stock_code

    @pytest.mark.asyncio
    async def test_get_trade_record_not_found(self, client):
        """Test getting a non-existent trade record"""
        response = await client.get("/api/trade-records/99999")

        assert response.status_code == 404


class TestUpdateTradeRecordAPI:
    """Tests for PUT /trade-records/{id} endpoint"""

    @pytest.mark.asyncio
    async def test_update_trade_record_success(self, client, sample_trade_record):
        """Test updating a trade record successfully"""
        response = await client.put(
            f"/api/trade-records/{sample_trade_record.id}",
            json={
                "quantity": 200,
                "remark": "更新后的备注",
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert data["quantity"] == 200
        assert data["remark"] == "更新后的备注"

    @pytest.mark.asyncio
    async def test_update_trade_record_not_found(self, client):
        """Test updating a non-existent trade record"""
        response = await client.put(
            "/api/trade-records/99999",
            json={"quantity": 200},
        )

        assert response.status_code == 404


class TestDeleteTradeRecordAPI:
    """Tests for DELETE /trade-records/{id} endpoint"""

    @pytest.mark.asyncio
    async def test_delete_trade_record_success(self, client, sample_trade_record):
        """Test deleting a trade record successfully"""
        response = await client.delete(f"/api/trade-records/{sample_trade_record.id}")

        assert response.status_code == 204

        # Verify record is deleted
        get_response = await client.get(f"/api/trade-records/{sample_trade_record.id}")
        assert get_response.status_code == 404

    @pytest.mark.asyncio
    async def test_delete_trade_record_not_found(self, client):
        """Test deleting a non-existent trade record"""
        response = await client.delete("/api/trade-records/99999")

        assert response.status_code == 404