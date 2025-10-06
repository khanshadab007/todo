# app/__init__.py
from flask import Flask
from .extensions import db

def create_app(config_object="config.Config"):
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_object(config_object)

    db.init_app(app)

    from .routes import main as main_bp
    app.register_blueprint(main_bp)

    with app.app_context():
        # import models so SQLAlchemy knows the tables, then create if not exists
        from . import models
        db.create_all()

    return app
