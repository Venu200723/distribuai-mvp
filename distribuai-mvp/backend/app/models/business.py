from sqlalchemy import String, Enum, Boolean, DateTime, Text, Float
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
import enum
from app.database import Base


class BusinessType(str, enum.Enum):
    RETAILER = "retailer"
    DISTRIBUTOR = "distributor"
    MANUFACTURER = "manufacturer"
    LOGISTICS = "logistics"


class Business(Base):
    __tablename__ = "businesses"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    type: Mapped[BusinessType] = mapped_column(Enum(BusinessType), nullable=False)
    gstin: Mapped[str | None] = mapped_column(String(20), nullable=True)
    city: Mapped[str | None] = mapped_column(String(100))
    state: Mapped[str | None] = mapped_column(String(100))
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)

    # Simple rules for permissioned autonomy (MVP)
    max_order_value: Mapped[float | None] = mapped_column(Float, nullable=True)
    preferred_suppliers: Mapped[str | None] = mapped_column(Text, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Business {self.name} ({self.type})>"
