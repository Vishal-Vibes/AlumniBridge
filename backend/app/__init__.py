import re

from flask import Flask
from flask_cors import CORS

from .core.config import Config
from .core.extensions import db, migrate, jwt


def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)

    # The regex is limited to GitHub Codespaces frontend port 5173 and is
    # intended for development. Production deployments must set an exact origin.
    codespaces_frontend_origin = re.compile(
        r"^https://[a-z0-9-]+-5173\.app\.github\.dev$"
    )
    CORS(
        app,
        resources={
            r"/api/*": {
                "origins": [
                    app.config["FRONTEND_ORIGIN"],
                    codespaces_frontend_origin,
                ]
            }
        },
    )

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    from .core.routes import core_bp
    from .modules.home_auth.routes import auth_bp

    app.register_blueprint(core_bp, url_prefix="/api/v1")
    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    return app
