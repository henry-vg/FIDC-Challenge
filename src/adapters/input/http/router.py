from flask import Flask

from .v1.health_routes import health_blueprint
from .v1.operations_routes import build_operations_blueprint
from .v1.jobs_routes import build_jobs_blueprint

from src.infra.wiring import ServicesBundle


def register_routes(app: Flask, services: ServicesBundle) -> None:
    app.register_blueprint(health_blueprint, url_prefix="/v1")

    app.register_blueprint(
        build_operations_blueprint(
            process_service=services.operations_process,
            export_service=services.operations_export,
        ),
        url_prefix="/v1/operations",
    )
    
    app.register_blueprint(
        build_jobs_blueprint(job_service=services.jobs),
        url_prefix="/v1/jobs",
    )
