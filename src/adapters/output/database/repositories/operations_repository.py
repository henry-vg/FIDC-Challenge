from datetime import date
from sqlalchemy import select
from src.core.ports.output.operations_repository_port import OperationsRepositoryPort
from ..models.operations_model import OperationsModel


class OperationsRepository(OperationsRepositoryPort):
    def __init__(self, session) -> None:
        self.session = session

    def save_operation(self, **kwargs) -> None:
        model = OperationsModel(
            id=kwargs["id"],
            fidc_id=kwargs["fidc_id"],
            operation_date=date.fromisoformat(
                kwargs["operation_date"]),
            asset_code=kwargs["asset_code"],
            operation_type=kwargs["operation_type"],
            quantity=kwargs["quantity"],
            status=kwargs.get("status", "EXECUTED"),
            execution_price=kwargs["execution_price"],
            total_value=kwargs["total_value"],
            tax_paid=kwargs["tax_paid"],
        )
        self.session.add(model)

    def list_by_fidc_and_period(self, fidc_id: str, date_from: str, date_to: str) -> list[dict]:
        df = date.fromisoformat(date_from)
        dt = date.fromisoformat(date_to)
        stmt = (
            select(OperationsModel)
            .where(OperationsModel.fidc_id == fidc_id)
            .where(OperationsModel.operation_date >= df)
            .where(OperationsModel.operation_date <= dt)
        )
        rows = self.session.execute(stmt).scalars().all()
        return [
            {
                "id": r.id,
                "fidc_id": r.fidc_id,
                "operation_date": r.operation_date.isoformat(),
                "asset_code": r.asset_code,
                "operation_type": r.operation_type,
                "quantity": r.quantity,
                "status": r.status,
                "execution_price": str(r.execution_price),
                "total_value": str(r.total_value),
                "tax_paid": str(r.tax_paid),
                "created_at": r.created_at.isoformat() if r.created_at else None,
            }
            for r in rows
        ]
