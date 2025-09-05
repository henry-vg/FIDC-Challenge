from pydantic import BaseModel
from typing import Literal
from datetime import datetime

class JobStatusResponse(BaseModel):
    job_id: str
    status: Literal["QUEUED", "PROCESSING", "COMPLETED", "FAILED"]
    total_operations: int
    processed: int
    failed: int
    estimated_completion: datetime | None = None
