from celery import Celery
from flask import Flask


def create_queue(app: Flask) -> Celery:
    config = app.config["CONFIG"]

    celery = Celery(
        app.import_name,
        broker=config.CELERY_BROKER_URL,
        backend=config.CELERY_RESULT_BACKEND,
        include=["src.adapters.output.queue.tasks"],
    )

    celery.conf.update(
        task_serializer="json",
        result_serializer="json",
        accept_content=["json"],
    )

    class FlaskContextTask(celery.Task):
        """Executa tasks dentro do app_context do Flask."""

        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)
    celery.Task = FlaskContextTask

    app.extensions["celery"] = celery
    return celery
