from typing import Protocol, List, TypedDict

class Operation(TypedDict):
    id: str
    asset_code: str
    operation_type: str     # "BUY" | "SELL"
    quantity: int
    operation_date: str

class OperationsProcessPort(Protocol):
    def enqueue_operations(self, fidc_id: str, operations: List[Operation]) -> str: ...
