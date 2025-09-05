from decimal import Decimal, getcontext, ROUND_HALF_UP

getcontext().prec = 28


def to_cents(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
