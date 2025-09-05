from typing import Protocol
from decimal import Decimal


class OperationsRepositoryPort(Protocol):
    def save_operation(
        self,
        *,
        fidc_id: str,
        operation_date: str,
        id: str,
        asset_code: str,
        operation_type: str,
        quantity: int,
        execution_price: Decimal,
        total_value: Decimal,
        tax_paid: Decimal,
        status: str,
    ) -> None: ...

    def list_by_fidc_and_period(
        self,
        fidc_id: str,
        date_from: str,
        date_to: str,
    ) -> list[dict]: ...
