from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
import sqlalchemy.orm as so

class Base(so.DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)
migrate = Migrate()
