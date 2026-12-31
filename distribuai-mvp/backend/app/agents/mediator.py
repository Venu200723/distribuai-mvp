"""
Mediator Agent – coordinates requests across businesses.

Responsibilities in MVP:
- Accept replenishment requests from retailer agents
- Discover eligible distributors
- Collect offers
- Rank / present offers for approval
- Track workflow state
"""

from typing import List, Dict, Any
from dataclasses import dataclass


@dataclass
class RankedOffer:
    offer_id: int
    distributor_name: str
    unit_price: float
    total_value: float
    delivery_days: int
    score: float


class MediatorAgent:
    def __init__(self):
        pass

    def rank_offers(self, offers: List[Dict[str, Any]], prefer_fast_delivery: bool = False) -> List[RankedOffer]:
        """
        Simple ranking for MVP:
        - Lower price is better
        - Faster delivery gets a small bonus if preferred
        """
        ranked = []
        for o in offers:
            price_score = 1000 / max(o["unit_price"], 0.01)
            delivery_score = 10 / max(o["delivery_days"], 1)

            score = price_score
            if prefer_fast_delivery:
                score += delivery_score * 2
            else:
                score += delivery_score * 0.5

            ranked.append(
                RankedOffer(
                    offer_id=o["id"],
                    distributor_name=o.get("distributor_name", "Unknown"),
                    unit_price=o["unit_price"],
                    total_value=o["unit_price"] * o["available_quantity"],
                    delivery_days=o["delivery_days"],
                    score=round(score, 2),
                )
            )

        return sorted(ranked, key=lambda x: x.score, reverse=True)
