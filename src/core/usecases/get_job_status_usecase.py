from src.core.ports.output.unit_of_work_port import UnitOfWorkPort


class GetJobStatusUseCase:
    def __init__(self, *, unit_of_work: UnitOfWorkPort) -> None:
        self.unit_of_work = unit_of_work

    def execute(self, job_id: str) -> dict:
        with self.unit_of_work as uow:
            return uow.processing_job_repository.get_status(job_id)
