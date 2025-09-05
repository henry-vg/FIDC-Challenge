from typing import Protocol
from .operations_repository_port import OperationsRepositoryPort
from .fidc_cash_repository_port import FIDCCashRepositoryPort
from .processing_jobs_repository_port import ProcessingJobsRepositoryPort


class UnitOfWorkPort(Protocol):
    operations_repository: OperationsRepositoryPort
    fidc_cash_repository: FIDCCashRepositoryPort
    processing_job_repository: ProcessingJobsRepositoryPort

    def __enter__(self) -> "UnitOfWorkPort": ...
    def __exit__(self, exc_type, exc, tb) -> None: ...
    def commit(self) -> None: ...
    def rollback(self) -> None: ...
