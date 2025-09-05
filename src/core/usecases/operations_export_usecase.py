import json
from src.core.ports.output.unit_of_work_port import UnitOfWorkPort
from src.core.ports.output.storage_port import StoragePort


class OperationsExportUseCase:
    def __init__(self, *, unit_of_work: UnitOfWorkPort, storage: StoragePort) -> None:
        self.unit_of_work = unit_of_work
        self.storage = storage

    def execute(self, fidc_id: str, date_from: str, date_to: str) -> str:
        if date_from > date_to:
            raise ValueError("date_from must be <= date_to")

        key = f"{fidc_id}/{date_from}_to_{date_to}.json"
        with self.unit_of_work as uow:
            operations: list[dict] = uow.operations_repository.list_by_fidc_and_period(
                fidc_id=fidc_id, date_from=date_from, date_to=date_to
            )
        payload = json.dumps(operations, ensure_ascii=False).encode("utf-8")
        return self.storage.put(key=key, content=payload, content_type="application/json")
