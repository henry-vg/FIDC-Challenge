import logging
from flask import Blueprint, request, Response
from pydantic import ValidationError

from src.adapters.input.http.responses import ok, problem
from .schemas.operations_schema import (
    OperationsExportRequest,
    OperationsExportResponse,
    OperationsProcessRequest,
    OperationsProcessResponse,
)

from src.core.ports.input.operations_process_port import OperationsProcessPort
from src.core.ports.input.operations_export_port import OperationsExportPort

log = logging.getLogger(__name__)


def build_operations_blueprint(
    process_service: OperationsProcessPort,
    export_service: OperationsExportPort,
) -> Blueprint:
    operations_blueprint = Blueprint(
        name="operations_v1",
        import_name=__name__,
    )

    @operations_blueprint.post("/process")
    def post_process() -> tuple[Response, int]:
        try:
            payload = OperationsProcessRequest.model_validate(
                request.get_json(force=True))
        except ValidationError as err:
            return problem(
                error="Invalid payload",
                status_code=400,
                detail=err.errors(),
            )

        job_id = process_service.enqueue_operations(
            fidc_id=payload.fidc_id,
            operations=[operation.model_dump()
                        for operation in payload.operations],
        )

        log.info("Job enqueued", extra={"job_id": job_id})

        return ok(
            content=OperationsProcessResponse(job_id=job_id).model_dump(),
            status_code=202,
        )

    @operations_blueprint.post("/export")
    def post_export() -> tuple[Response, int]:
        try:
            payload = OperationsExportRequest.model_validate(
                request.get_json(force=True))
        except ValidationError as err:
            return problem(
                error="Invalid payload",
                status_code=400,
                detail=err.errors(),
            )

        location = export_service.export(
            fidc_id=payload.fidc_id,
            date_from=payload.date_from.isoformat(),
            date_to=payload.date_to.isoformat(),
        )

        if not location:
            return problem("Fail to export", status_code=500, detail="Storage did not return 'location'")

        return ok(
            content=OperationsExportResponse(location=location).model_dump(),
            status_code=202,
        )

    return operations_blueprint
