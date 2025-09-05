from decimal import Decimal
from src.core.domain.operations_domain import Operation, OperationType


def test_buy_calc():
    op = Operation(id="t1", asset_code="TEST",
                   operation_type=OperationType.BUY, quantity=100)
    price = Decimal("50.00")
    execution_price, tax, total = op.compute(price)
    assert execution_price == Decimal("50.00")
    assert tax == Decimal("25.00")
    assert total == Decimal("5025.00")


def test_sell_calc():
    op = Operation(id="t2", asset_code="TEST",
                   operation_type=OperationType.SELL, quantity=100)
    price = Decimal("50.00")
    _, tax, total = op.compute(price)
    assert tax == Decimal("15.00")
    assert total == Decimal("4985.00")
