from flask import Flask
from flask_cors import CORS
from .core.config import Config
from .core.extensions import db, migrate, jwt

def create_app(config_object=Config):
    app = Flask(__name__)
    app.config.from_object(config_object)
    CORS(app, resources={r"/api/*": {"origins": app.config["FRONTEND_ORIGIN"]}})
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    from .core.routes import core_bp
    from .modules.home_auth.routes import auth_bp
    from .modules.home_auth.models import User  # register identity model with SQLAlchemy metadata
    from .modules.student_portal.models import Department, StudentRegistryRecord, DataImportAudit
    app.register_blueprint(core_bp, url_prefix="/api/v1")
    app.register_blueprint(auth_bp, url_prefix="/api/v1/auth")
    return app
