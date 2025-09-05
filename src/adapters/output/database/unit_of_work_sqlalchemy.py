from typing import Optional
from sqlalchemy.orm import Session, sessionmaker
from src.core.ports.output.unit_of_work_port import UnitOfWorkPort

from .repositories.operations_repository import OperationsRepository
from .repositories.fidc_cash_repository import SqlAlchemyFIDCCashRepository
from .repositories.processing_jobs_repository import ProcessingJobsRepository


class SqlAlchemyUnitOfWork(UnitOfWorkPort):
    def __init__(self, session_factory: sessionmaker) -> None:
        self._session_factory = session_factory
        self.session: Optional[Session] = None

        self.operations_repository = None
        self.fidc_cash_repository = None
        self.processing_job_repository = None

    def __enter__(self) -> "SqlAlchemyUnitOfWork":
        self.session = self._session_factory()
        self.session.begin()
        self.operations_repository = OperationsRepository(self.session)
        self.fidc_cash_repository = SqlAlchemyFIDCCashRepository(self.session)
        self.processing_job_repository = ProcessingJobsRepository(self.session)
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        try:
            if exc_type:
                self.session.rollback()
            else:
                self.session.commit()
        finally:
            self.session.close()
            self.session = None
            self.operations_repository = None
            self.fidc_cash_repository = None
            self.processing_job_repository = None

    def commit(self) -> None:
        self.session.commit()

    def rollback(self) -> None:
        self.session.rollback()
