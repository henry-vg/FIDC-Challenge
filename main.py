from src.infra.http_server import create_app
from src.infra.config import Config

app = create_app()

if __name__ == "__main__":
    config: Config = app.config["CONFIG"]
    app.run(
        host=config.FLASK_HOST,
        port=config.FLASK_PORT,
        debug=config.FLASK_DEBUG,
    )
