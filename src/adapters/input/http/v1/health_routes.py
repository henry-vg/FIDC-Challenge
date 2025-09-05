import logging
from flask import Blueprint
from src.adapters.input.http.v1.schemas.health_schema import Health
from src.adapters.input.http.responses import ok

log = logging.getLogger(__name__)

health_blueprint = Blueprint("health_v1", __name__)


@health_blueprint.get("/health")
def get_health():
    return ok(
        content=Health().model_dump(),
        status_code=200,
    )
