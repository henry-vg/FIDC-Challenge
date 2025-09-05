from typing import Protocol
from decimal import Decimal


class FIDCCashRepositoryPort(Protocol):
    def get_cash(self, fidc_id: str) -> Decimal: ...
    def set_cash(self, fidc_id: str, amount: Decimal) -> None: ...
