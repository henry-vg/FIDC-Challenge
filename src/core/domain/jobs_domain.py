from dataclasses import dataclass
from enum import StrEnum


class JobStatus(StrEnum):
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"


@dataclass(slots=True)
class ProcessingJob:
    job_id: str
    status: JobStatus
    total_operations: int
    processed: int = 0
    failed: int = 0
