from flask import Flask
from .extensions import db, migrate
from app.main.home import home_bp
from app.main.dashboard import dashboard_bp
from app.main.auth import authenticate_bp
from app.main.logout import logout_bp
from app.main.add import addform_bp
from dotenv import load_dotenv

load_dotenv()
from config import Config

# application factory function-its a dfunction used to create and configure the flask application instance dynamically at runtime
def create_app():
    app=Flask(__name__, static_folder='static')


    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    
    app.register_blueprint(home_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(authenticate_bp)
    app.register_blueprint(logout_bp)
    app.register_blueprint(addform_bp)


    return app

