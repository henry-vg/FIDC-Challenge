from __future__ import annotations
from flask import jsonify


def ok(
    content: object,
    status_code: int = 200,
):
    return jsonify({"content": content}), status_code


def problem(
    error: str,
    *,
    status_code: int,
    detail: str | None = None,
):
    payload: dict[str, object] = {"error": error}
    if detail:
        payload["detail"] = detail
    return jsonify(payload), status_code
