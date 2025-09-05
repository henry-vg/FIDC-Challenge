from decimal import Decimal
from ..models.fidc_cash_model import FIDCCashModel


class SqlAlchemyFIDCCashRepository:
    def __init__(self, session) -> None:
        self.session = session

    def get_cash(self, fidc_id: str) -> Decimal:
        row = self.session.get(FIDCCashModel, fidc_id)
        if not row:
            return Decimal("0.00")
        return Decimal(row.available_cash)

    def set_cash(self, fidc_id: str, amount: Decimal) -> None:
        row = self.session.get(FIDCCashModel, fidc_id)
        if not row:
            row = FIDCCashModel(fidc_id=fidc_id, available_cash=amount)
            self.session.add(row)
        else:
            row.available_cash = amount
