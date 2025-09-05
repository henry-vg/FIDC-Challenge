from typing import List
from src.core.ports.input.operations_process_port import OperationsProcessPort, Operation
from src.core.usecases.operations_process_usecase import OperationsProcessUseCase


class OperationsProcessService(OperationsProcessPort):
    def __init__(self, usecase: OperationsProcessUseCase) -> None:
        self.usecase = usecase

    def enqueue_operations(self, fidc_id: str, operations: List[Operation]) -> str:
        return self.usecase.enqueue(
            fidc_id=fidc_id,
            operations=operations,
        )
