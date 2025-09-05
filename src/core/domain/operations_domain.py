from dataclasses import dataclass
from enum import StrEnum
from decimal import Decimal
from .shared.money import to_cents


class OperationType(StrEnum):
    BUY = "BUY"
    SELL = "SELL"


TAX_BUY = Decimal("0.005")
TAX_SELL = Decimal("0.003")


@dataclass(slots=True)
class Operation:
    id: str
    asset_code: str
    operation_type: OperationType
    quantity: int

    def validate(self) -> None:
        if self.quantity <= 0:
            raise ValueError("quantity must be > 0")

    def compute(self, price: Decimal) -> tuple[Decimal, Decimal, Decimal]:
        if price <= 0:
            raise ValueError("price must be > 0")
        self.validate()

        gross = Decimal(self.quantity) * price
        if self.operation_type is OperationType.BUY:
            tax = to_cents(gross * TAX_BUY)
            total = to_cents(gross + tax)
        else:
            tax = to_cents(gross * TAX_SELL)
            total = to_cents(gross - tax)
        return (to_cents(price), tax, total)
