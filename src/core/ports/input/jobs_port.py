from typing import Protocol, TypedDict

class JobStatus(TypedDict, total=False):
    job_id: str
    status: str     # "PROCESSING" | "COMPLETED" | "FAILED"
    total_operations: int
    processed: int
    failed: int
    estimated_completion: str | None

class JobsPort(Protocol):
    def get_status(self, job_id: str) -> JobStatus: ...
