import logging
from flask import Blueprint, Response
from src.adapters.input.http.responses import ok, problem
from .schemas.jobs_schema import JobStatusResponse
from src.core.ports.input.jobs_port import JobsPort

log = logging.getLogger(__name__)


def build_jobs_blueprint(
    job_service: JobsPort,
) -> Blueprint:
    jobs_blueprint = Blueprint(
        name="jobs_v1",
        import_name=__name__,
    )

    @jobs_blueprint.get("/<job_id>/status")
    def get_job_status(job_id: str) -> tuple[Response, int]:
        try:
            status = job_service.get_status(job_id)
        except KeyError:
            return problem(error="Job not found", status_code=404)

        return ok(
            content=JobStatusResponse(
                job_id=status["job_id"],
                status=status["status"],
                total_operations=status["total_operations"],
                processed=status["processed"],
                failed=status["failed"],
                estimated_completion=status.get("estimated_completion"),
            ).model_dump(),
            status_code=200,
        )

    return jobs_blueprint
