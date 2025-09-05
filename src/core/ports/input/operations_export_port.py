from typing import Protocol

class OperationsExportPort(Protocol):
    def export(self, fidc_id: str, date_from: str, date_to: str) -> str: ...
