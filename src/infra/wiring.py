from dataclasses import dataclass
from sqlalchemy.orm import sessionmaker
from celery import Celery

from src.core.usecases.operations_process_usecase import OperationsProcessUseCase
from src.core.usecases.operations_export_usecase import OperationsExportUseCase
from src.core.usecases.get_job_status_usecase import GetJobStatusUseCase

from src.adapters.input.services.operations_process_service import OperationsProcessService
from src.adapters.input.services.operations_export_service import OperationsExportService
from src.adapters.input.services.jobs_service import JobsService


from src.adapters.output.database.unit_of_work_sqlalchemy import SqlAlchemyUnitOfWork
from src.adapters.output.queue.celery_queue import CeleryQueue
from src.adapters.output.storage.s3_storage import S3Storage
from src.adapters.output.storage.local_storage import LocalStorage
from src.adapters.output.price.price_feed import PriceFeed

from src.infra.config import Config


@dataclass(frozen=True)
class ServicesBundle:
    operations_process: OperationsProcessService
    operations_export: OperationsExportService
    jobs: JobsService


def create_services(
        config: Config,
        session_factory: sessionmaker,
        celery: Celery,
) -> ServicesBundle:
    unit_of_work = SqlAlchemyUnitOfWork(session_factory)

    queue = CeleryQueue(celery=celery)

    if all([
        getattr(config, "S3_ENDPOINT_URL", None),
        getattr(config, "S3_ACCESS_KEY", None),
        getattr(config, "S3_SECRET_KEY", None),
        getattr(config, "S3_BUCKET", None),
    ]):
        storage = S3Storage(
            endpoint_url=config.S3_ENDPOINT_URL,
            access_key=config.S3_ACCESS_KEY,
            secret_key=config.S3_SECRET_KEY,
            bucket=config.S3_BUCKET,
        )
    else:
        storage = LocalStorage(config.EXPORT_DIR)

    pricing_provider = PriceFeed(base_url=config.PRICE_API_URL)

    process_usecase = OperationsProcessUseCase(
        pricing_provider=pricing_provider,
        unit_of_work=unit_of_work,
        queue=queue,
    )
    export_usecase = OperationsExportUseCase(
        unit_of_work=unit_of_work,
        storage=storage,
    )
    jobs_usecase = GetJobStatusUseCase(
        unit_of_work=unit_of_work,
    )

    return ServicesBundle(
        operations_process=OperationsProcessService(usecase=process_usecase),
        operations_export=OperationsExportService(usecase=export_usecase),
        jobs=JobsService(usecase=jobs_usecase),
    )
