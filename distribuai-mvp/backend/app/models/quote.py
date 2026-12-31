from sqlalchemy import Float, ForeignKey, DateTime, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from app.database import Base


class SupplierOffer(Base):
    __tablename__ = "supplier_offers"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    request_id: Mapped[int] = mapped_column(ForeignKey("replenishment_requests.id"), index=True)
    distributor_id: Mapped[int] = mapped_column(ForeignKey("businesses.id"), index=True)

    unit_price: Mapped[float] = mapped_column(Float, nullable=False)
    available_quantity: Mapped[float] = mapped_column(Float, nullable=False)
    min_order_quantity: Mapped[float] = mapped_column(Float, default=1.0)
    delivery_days: Mapped[int] = mapped_column(Integer, default=2)

    is_selected: Mapped[bool] = mapped_column(Boolean, default=False)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
