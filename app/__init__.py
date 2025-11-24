from flask import Flask
from app.config import DevConfig
from dotenv import load_dotenv

from .home import main_bp
from .projects import projects_bp

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(DevConfig)
    app.register_blueprint(main_bp)
    app.register_blueprint(projects_bp)
    return app