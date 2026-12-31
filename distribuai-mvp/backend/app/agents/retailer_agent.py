"""
Retailer Agent – monitors stock and creates replenishment requests.

In the full system this will use structured tool calls + LLM reasoning.
For the MVP we keep the core logic deterministic and auditable.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class StockAlert:
    product_id: int
    product_name: str
    current_available: float
    threshold: float
    days_of_cover: Optional[float] = None


class RetailerAgent:
    def __init__(self, business_id: int, max_auto_order_value: float = 50000.0):
        self.business_id = business_id
        self.max_auto_order_value = max_auto_order_value

    def should_create_request(self, alert: StockAlert) -> bool:
        """Simple rule: create request when available stock is at or below threshold."""
        return alert.current_available <= alert.threshold

    def recommend_quantity(self, alert: StockAlert, sales_velocity: float = 10.0, lead_time_days: int = 3) -> float:
        """Very simple days-of-cover based recommendation."""
        target_days = 14
        needed = max(0.0, (target_days * sales_velocity) - alert.current_available)
        return round(needed, 2)

    def can_auto_approve(self, total_value: float) -> bool:
        return total_value <= self.max_auto_order_value
