from src.core.ports.input.operations_export_port import OperationsExportPort
from src.core.usecases.operations_export_usecase import OperationsExportUseCase


class OperationsExportService(OperationsExportPort):
    def __init__(self, usecase: OperationsExportUseCase) -> None:
        self.usecase = usecase

    def export(self, fidc_id: str, date_from: str, date_to: str) -> str:
        return self.usecase.execute(
            fidc_id=fidc_id,
            date_from=date_from,
            date_to=date_to,
        )
