import requests
from decimal import Decimal
from src.core.errors import ExternalServiceError

class PriceFeed:
    def __init__(self, base_url: str) -> None:
        self.base_url = base_url.rstrip("/")

    def get_price(self, asset_code: str) -> Decimal:
        try:
            response = requests.get(f"{self.base_url}/prices/{asset_code}", timeout=3)
            if response.status_code in (429, 503):
                raise ExternalServiceError(f"Upstream unavailable ({response.status_code})")
            response.raise_for_status()
            data = response.json()
            price = Decimal(data["price"])
            if price <= 0:
                raise ExternalServiceError("Invalid price")
            return price
        except requests.RequestException as e:
            raise ExternalServiceError(str(e))
