from dataclasses import dataclass
from decimal import Decimal
from .shared.money import to_cents


@dataclass(slots=True)
class FIDC:
    fidc_id: str
    available_cash: Decimal

    def debit(self, amount: Decimal) -> None:
        amount = to_cents(amount)
        if amount <= 0:
            raise ValueError("debit amount must be > 0")
        if self.available_cash < amount:
            raise ValueError("insufficient cash")
        self.available_cash = to_cents(self.available_cash - amount)

    def credit(self, amount: Decimal) -> None:
        amount = to_cents(amount)
        if amount <= 0:
            raise ValueError("credit amount must be > 0")
        self.available_cash = to_cents(self.available_cash + amount)
