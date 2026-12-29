from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from app.routes import main
from app.config import DevConfig

def create_app(config_class=DevConfig):
    todoapp = Flask(__name__)
    todoapp.config.from_object(config_class)
    print(f"db = {config_class.SQLALCHEMY_DATABASE_URI}")
    db = SQLAlchemy()
    db.init_app(todoapp)
    todoapp.register_blueprint(main, url_prefix="/todo")
    return todoapp

