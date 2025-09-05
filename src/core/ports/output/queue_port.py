from typing import Protocol


class QueuePort(Protocol):
    def enqueue_process(self, fidc_id: str,
                        operations: list[dict], job_id: str) -> str: ...
