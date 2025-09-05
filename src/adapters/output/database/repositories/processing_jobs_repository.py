from __future__ import annotations
from datetime import datetime, timezone, timedelta
from ..models.processing_jobs_model import ProcessingJobsModel


class ProcessingJobsRepository:
    def __init__(self, session) -> None:
        self.session = session

    def create_job(self, job_id: str, total_operations: int) -> None:
        self.session.add(ProcessingJobsModel(
            job_id=job_id,
            total_operations=total_operations,
            status="QUEUED",
        ))

    def mark_processing(self, job_id: str) -> None:
        job = self.session.get(ProcessingJobsModel, job_id)
        if job is None:
            self.create_job(job_id, total_operations=0)
            job = self.session.get(ProcessingJobsModel, job_id)
        job.status = "PROCESSING"

    def incr_processed(self, job_id: str, n: int = 1) -> None:
        job = self.session.get(ProcessingJobsModel, job_id)
        if job is None:
            self.create_job(job_id, total_operations=0)
            job = self.session.get(ProcessingJobsModel, job_id)
        job.processed += n

    def incr_failed(self, job_id: str, n: int = 1) -> None:
        job = self.session.get(ProcessingJobsModel, job_id)
        if job is None:
            self.create_job(job_id, total_operations=0)
            job = self.session.get(ProcessingJobsModel, job_id)
        job.failed += n

    def mark_completed(self, job_id: str) -> None:
        job = self.session.get(ProcessingJobsModel, job_id)
        if job is None:
            self.create_job(job_id, total_operations=0)
            job = self.session.get(ProcessingJobsModel, job_id)
        job.status = "COMPLETED"
        job.completed_at = datetime.now(timezone.utc)

    def mark_failed(self, job_id: str) -> None:
        job = self.session.get(ProcessingJobsModel, job_id)
        if job is None:
            self.create_job(job_id, total_operations=0)
            job = self.session.get(ProcessingJobsModel, job_id)
        job.status = "FAILED"
        job.completed_at = datetime.now(timezone.utc)

    def get_status(self, job_id: str) -> dict:
        job = self.session.get(ProcessingJobsModel, job_id)
        if not job:
            raise KeyError(job_id)

        eta_iso = None
        if job.status == "PROCESSING" and job.processed > 0:
            now = datetime.now(timezone.utc)
            elapsed = (now - job.created_at).total_seconds()
            avg = elapsed / max(job.processed, 1)
            remaining = max(job.total_operations - job.processed, 0)
            eta = now + timedelta(seconds=avg * remaining)
            eta_iso = eta.isoformat()

        if job.status in {"COMPLETED", "FAILED"} and job.completed_at:
            eta_iso = job.completed_at.isoformat()

        return {
            "job_id": job.job_id,
            "status": job.status,
            "total_operations": job.total_operations,
            "processed": job.processed,
            "failed": job.failed,
            "estimated_completion": eta_iso,
        }

    def set_counters(self, job_id: str, *, processed: int, failed: int) -> None:
        job = self.session.get(ProcessingJobsModel, job_id)
        if job is None:
            self.create_job(job_id, total_operations=processed + failed)
            job = self.session.get(ProcessingJobsModel, job_id)
        job.processed = processed
        job.failed = failed
        self.session.add(job)
