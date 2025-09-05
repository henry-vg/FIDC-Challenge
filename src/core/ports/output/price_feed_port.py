from typing import Protocol
from decimal import Decimal


class PriceFeedPort(Protocol):
    def get_price(self, asset_code: str) -> Decimal: ...
