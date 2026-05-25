from flask import Flask

from .routes import main_bp
from .api_routes import api_bp


def create_app():

    app = Flask(__name__)

    app.register_blueprint(main_bp)

    app.register_blueprint(api_bp)

    return app