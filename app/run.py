import os

from flask import Flask, current_app
from app.routes.backend import backend
from app.routes.frontend import frontend
from app import db


def create_app():
    app = Flask(__name__)
    basedir = os.path.abspath(os.path.dirname(__file__))
    data_dir = os.path.join(basedir, 'data')
    os.makedirs(data_dir, exist_ok=True)

    app.config["DATABASE"] = os.path.join(data_dir, 'users.db')
    db.init_app(app)

    app.register_blueprint(backend)
    app.register_blueprint(frontend)

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)