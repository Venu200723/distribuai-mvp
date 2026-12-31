"""
Distributor Agent – responds to replenishment requests with offers.
"""

from dataclasses import dataclass
from typing import Optional
from datetime import datetime, timedelta


@dataclass
class OfferProposal:
    unit_price: float
    available_quantity: float
    min_order_quantity: float
    delivery_days: int
    expires_at: datetime


class DistributorAgent:
    def __init__(self, business_id: int):
        self.business_id = business_id

    def create_offer(
        self,
        requested_qty: float,
        available_stock: float,
        base_price: float,
        delivery_days: int = 2,
        moq: float = 1.0,
    ) -> Optional[OfferProposal]:
        if available_stock < moq:
            return None

        offered_qty = min(requested_qty, available_stock)

        return OfferProposal(
            unit_price=base_price,
            available_quantity=offered_qty,
            min_order_quantity=moq,
            delivery_days=delivery_days,
            expires_at=datetime.utcnow() + timedelta(hours=24),
        )
