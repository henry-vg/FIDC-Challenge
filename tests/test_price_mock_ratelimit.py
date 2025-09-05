from src.adapters.output.price.mock_price_blueprint import mock_price_blueprint
from flask import Flask


def make_app():
    app = Flask(__name__)
    app.register_blueprint(mock_price_blueprint, url_prefix="/v1/mock")
    return app


def test_price_mock_ratelimit():
    app = make_app()
    client = app.test_client()
    results = [client.get("/v1/mock/prices/TEST") for _ in range(11)]
    statuses = [r.status_code for r in results]
    assert statuses.count(429) >= 1
