from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal
from sqlalchemy import String, Numeric, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from src.infra.database import Base


class FIDCCashModel(Base):
    __tablename__ = "fidc_cash"

    fidc_id: Mapped[str] = mapped_column(String, primary_key=True)
    available_cash: Mapped[Decimal] = mapped_column(Numeric(18, 2))
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )
''