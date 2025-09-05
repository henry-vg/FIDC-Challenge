from __future__ import annotations
import uuid

from decimal import Decimal
from typing import Sequence, Any

from src.core.domain.operations_domain import Operation, OperationType
from src.core.domain.fidc_domain import FIDC
from src.core.ports.output.price_feed_port import PriceFeedPort
from src.core.ports.output.unit_of_work_port import UnitOfWorkPort
from src.core.ports.output.queue_port import QueuePort
from src.core.errors import BusinessRuleError, ExternalServiceError


def _normalize_date(raw: Any) -> str:
    if isinstance(raw, dict) and raw.get("__type__") == "date":
        return str(raw.get("__value__"))
    return str(raw) if raw is not None else ""


class OperationsProcessUseCase:
    def __init__(
        self,
        *,
        pricing_provider: PriceFeedPort,
        unit_of_work: UnitOfWorkPort,
        queue: QueuePort,
    ) -> None:
        self.pricing_provider = pricing_provider
        self.unit_of_work = unit_of_work
        self.queue = queue

    def enqueue(self, fidc_id: str, operations: Sequence[dict]) -> str:
        job_id = str(uuid.uuid4())
        with self.unit_of_work as uow:
            uow.processing_job_repository.create_job(
                job_id, total_operations=len(operations))
            uow.commit()
        self.queue.enqueue_process(fidc_id, list(operations), job_id=job_id)
        return job_id

    def process_now(
        self,
        fidc_id: str,
        operations: Sequence[dict],
        job_id: str | None = None
    ) -> None:
        total_ops = len(operations)

        if job_id:
            with self.unit_of_work as uow_status:
                uow_status.processing_job_repository.mark_processing(job_id)
                uow_status.commit()

        try:
            with self.unit_of_work as uow_tx:
                available = uow_tx.fidc_cash_repository.get_cash(fidc_id) or 0
                fidc = FIDC(fidc_id=fidc_id, available_cash=Decimal(available))

                for op in operations:
                    operation = Operation(
                        id=op["id"],
                        asset_code=op["asset_code"],
                        operation_type=OperationType(op["operation_type"]),
                        quantity=int(op["quantity"]),
                    )

                    price = self.pricing_provider.get_price(
                        operation.asset_code)
                    execution_price, tax_amount, total_value = operation.compute(
                        price)

                    if operation.operation_type is OperationType.BUY:
                        fidc.debit(total_value)
                    else:
                        fidc.credit(total_value)

                    uow_tx.operations_repository.save_operation(
                        id=operation.id,
                        fidc_id=fidc_id,
                        operation_date=_normalize_date(
                            op.get("operation_date")),
                        asset_code=operation.asset_code,
                        operation_type=operation.operation_type.value,
                        quantity=operation.quantity,
                        execution_price=execution_price,
                        total_value=total_value,
                        tax_paid=tax_amount,
                        status="EXECUTED",
                    )

                uow_tx.fidc_cash_repository.set_cash(
                    fidc.fidc_id, fidc.available_cash)

                uow_tx.commit()

        except ValueError as e:
            if job_id:
                with self.unit_of_work as uow_status:
                    if hasattr(uow_status.processing_job_repository, "set_counters"):
                        uow_status.processing_job_repository.set_counters(
                            job_id, processed=0, failed=total_ops)
                    try:
                        uow_status.processing_job_repository.mark_failed(
                            job_id, reason=str(e))
                    except TypeError:
                        uow_status.processing_job_repository.mark_failed(
                            job_id)
                    uow_status.commit()
            raise BusinessRuleError(str(e))

        except ExternalServiceError:
            raise

        except Exception as e:
            if job_id:
                with self.unit_of_work as uow_status:
                    if hasattr(uow_status.processing_job_repository, "set_counters"):
                        uow_status.processing_job_repository.set_counters(
                            job_id, processed=0, failed=total_ops)
                    try:
                        uow_status.processing_job_repository.mark_failed(
                            job_id, reason="unexpected error")
                    except TypeError:
                        uow_status.processing_job_repository.mark_failed(
                            job_id)
                    uow_status.commit()
            raise

        if job_id:
            with self.unit_of_work as uow_status:
                if hasattr(uow_status.processing_job_repository, "set_counters"):
                    uow_status.processing_job_repository.set_counters(
                        job_id, processed=total_ops, failed=0)
                uow_status.processing_job_repository.mark_completed(job_id)
                uow_status.commit()
