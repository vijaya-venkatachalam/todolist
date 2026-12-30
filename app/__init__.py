from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.config import DevConfig

def create_app(config_class=DevConfig):
    todoapp = Flask(__name__)
    todoapp.config.from_object(config_class)
    db = SQLAlchemy()
    db.init_app(todoapp)
    from app.routes import main
    todoapp.register_blueprint(main, url_prefix="/todo")
    return todoapp

