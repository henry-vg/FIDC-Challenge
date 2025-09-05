from src.core.ports.input.jobs_port import JobsPort
from src.core.usecases.get_job_status_usecase import GetJobStatusUseCase


class JobsService(JobsPort):
    def __init__(self, usecase: GetJobStatusUseCase) -> None:
        self.usecase = usecase

    def get_status(self, job_id: str) -> dict:
        return self.usecase.execute(job_id=job_id)
