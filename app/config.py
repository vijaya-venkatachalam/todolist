import os
basedir = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY=os.environ.get("SECRET_KEY")
    
class DevConfig:
    SECRET_KEY=os.environ.get("SECRET_KEY", "dev-only")
    db_path = 'sqlite:///'+os.path.join(basedir, 'todo.db')
    SQLALCHEMY_DATABASE_URI=os.environ.get("DATABASE_URL", db_path)

class TestingConfig:
    TESTING = True
    SECRET_KEY="testing-only"
    SQLALCHEMY_DATABASE_URI="sqlite:///home/vijaya/vv/python/todolist/app/test.db"

class ProductionConfig:
    pass

