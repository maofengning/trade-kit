"""Database models for Trade Kit Backend"""

from enum import Enum


class TradeDirection(str, Enum):
    """Trade direction enum"""
    BUY = "buy"
    SELL = "sell"


__all__ = ["TradeDirection"]