from flask import Flask
from src.infra.logging import setup_logging
from src.infra.config import load_config
from src.infra.database import make_engine, make_session_factory, Base
from src.infra.wiring import create_services
from src.infra.http_error_handlers import register_http_error_handlers
from src.infra.queue import create_queue
from src.adapters.input.http.router import register_routes
from src.adapters.output.price.mock_price_blueprint import mock_price_blueprint


def create_app() -> Flask:
    app = Flask(__name__)

    config = load_config()
    app.config["CONFIG"] = config

    setup_logging(config=config)

    engine = make_engine(config.DATABASE_URL)
    session_factory = make_session_factory(engine=engine)

    if config.ENVIRONMENT.strip().upper() == "DEV":
        Base.metadata.create_all(bind=engine)

        # Cria uma entrada com cash para teste
        from sqlalchemy import select
        from decimal import Decimal
        from src.adapters.output.database.models.fidc_cash_model import FIDCCashModel

        Session = make_session_factory(engine)
        with Session() as session:
            exists = session.execute(
                select(FIDCCashModel).where(FIDCCashModel.fidc_id == "FIDC1")
            ).scalar_one_or_none()
            if not exists:
                session.add(FIDCCashModel(fidc_id="FIDC1", available_cash=Decimal("1000000.00")))
                session.commit()

    queue = create_queue(app)

    services = create_services(
        config=config,
        session_factory=session_factory,
        celery=queue,
    )

    register_routes(
        app=app,
        services=services,
    )

    app.register_blueprint(mock_price_blueprint, url_prefix="/v1/mock")

    register_http_error_handlers(app=app)

    return app
