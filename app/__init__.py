from flask import Flask
from app.config import DevConfig
from app.extensions import db, migrate

def create_app(config_class=DevConfig):
    todoapp = Flask(__name__)
    todoapp.config.from_object(config_class)
    db.init_app(todoapp)
    migrate.init_app(todoapp, db)
    from app.routes import main
    todoapp.register_blueprint(main, url_prefix="/todo")
    return todoapp

