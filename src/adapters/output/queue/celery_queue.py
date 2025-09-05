from celery import Celery


class CeleryQueue:
    def __init__(self, celery: Celery) -> None:
        self._celery = celery

    def enqueue_process(self, fidc_id: str, operations: list[dict], job_id: str) -> str:
        self._celery.send_task("tasks.process_operations", args=[
            job_id, fidc_id, operations])
        return job_id
