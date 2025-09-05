from flask import Flask
from werkzeug.exceptions import HTTPException
from src.adapters.input.http.responses import problem
from src.core.errors import (
    BusinessRuleError,
    NotFoundError,
    NotConfiguredError,
    ExternalServiceError,
)


def register_http_error_handlers(app: Flask) -> None:
    @app.errorhandler(BusinessRuleError)
    def handle_business(e: BusinessRuleError):
        return problem(error="Invalid request", status_code=400, detail=str(e))

    @app.errorhandler(NotFoundError)
    def handle_not_found(e: NotFoundError):
        return problem(error="Not Found", status_code=404, detail=str(e))

    @app.errorhandler(NotConfiguredError)
    def handle_not_configured(e: NotConfiguredError):
        return problem(error="Not Implemented", status_code=501, detail=str(e))

    @app.errorhandler(ExternalServiceError)
    def handle_external(e: ExternalServiceError):
        return problem(error="Bad Gateway", status_code=502, detail=str(e))

    @app.errorhandler(HTTPException)
    def handle_http(e: HTTPException):
        return problem(error=e.name or "HTTP Error", status_code=e.code or 500, detail=e.description)

    @app.errorhandler(Exception)
    def handle_unexpected(e: Exception):
        return problem(error="Internal Server Error", status_code=500, detail=str(e))
