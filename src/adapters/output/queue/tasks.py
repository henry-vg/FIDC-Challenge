from celery.utils.log import get_task_logger
from celery import shared_task
from src.infra.database import make_engine, make_session_factory
from src.core.usecases.operations_process_usecase import OperationsProcessUseCase
from src.adapters.output.database.unit_of_work_sqlalchemy import SqlAlchemyUnitOfWork
from src.adapters.output.price.price_feed import PriceFeed
from src.core.errors import ExternalServiceError
from flask import current_app

log = get_task_logger(__name__)


@shared_task(
    name="tasks.process_operations",
    autoretry_for=(ExternalServiceError,),
    retry_backoff=True,
    retry_backoff_max=60,
    retry_jitter=True,
    max_retries=5,
)
def process_operations(job_id: str, fidc_id: str, operations: list[dict]):
    config = current_app.config["CONFIG"]
    engine = make_engine(config.DATABASE_URL)
    session_factory = make_session_factory(engine)
    uow = SqlAlchemyUnitOfWork(session_factory)
    pricing = PriceFeed(base_url=config.PRICE_API_URL)
    usecase = OperationsProcessUseCase(
        pricing_provider=pricing, unit_of_work=uow, queue=None)
    log.info("Worker: starting job", extra={"job_id": job_id})
    usecase.process_now(fidc_id=fidc_id, operations=operations, job_id=job_id)
    log.info("Worker: finished job", extra={"job_id": job_id})
