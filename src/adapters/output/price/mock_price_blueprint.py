from __future__ import annotations
from flask import Blueprint, jsonify, abort, current_app
from decimal import Decimal
import random, time, threading
from collections import deque

mock_price_blueprint = Blueprint("mock_price", __name__)

_REQS = deque()
_LOCK = threading.Lock()
_WINDOW_SECONDS = 60
_LIMIT = 10

def _allow():
    now = time.time()
    with _LOCK:
        while _REQS and (now - _REQS[0]) > _WINDOW_SECONDS:
            _REQS.popleft()
        if len(_REQS) >= _LIMIT:
            return False
        _REQS.append(now)
        return True

@mock_price_blueprint.get("/prices/<asset_code>")
def get_price(asset_code: str):
    if not _allow():
        abort(429, "rate limit exceeded")

    if random.random() < 0.30:
        abort(503, "upstream error")

    price = Decimal(random.uniform(10, 100)).quantize(Decimal("0.01"))
    return jsonify({"asset_code": asset_code, "price": str(price)})
