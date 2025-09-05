from __future__ import annotations

from datetime import datetime, date, timezone
from decimal import Decimal
from sqlalchemy import String, Integer, Numeric, DateTime, Date
from sqlalchemy.orm import Mapped, mapped_column
from src.infra.database import Base


class OperationsModel(Base):
    __tablename__ = "operations"

    id: Mapped[str] = mapped_column(String, primary_key=True)
    fidc_id: Mapped[str] = mapped_column(String, nullable=False)
    operation_date: Mapped[date] = mapped_column(Date, nullable=False)

    asset_code: Mapped[str] = mapped_column(String, nullable=False)
    operation_type: Mapped[str] = mapped_column(String, nullable=False)
    quantity: Mapped[int] = mapped_column(Integer, nullable=False)
    status: Mapped[str] = mapped_column(String, default="EXECUTED")
    execution_price: Mapped[Decimal] = mapped_column(Numeric(18, 2))
    total_value:    Mapped[Decimal] = mapped_column(Numeric(18, 2))
    tax_paid:       Mapped[Decimal] = mapped_column(Numeric(18, 2))

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )
