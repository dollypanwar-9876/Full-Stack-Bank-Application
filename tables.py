from sqlalchemy import inspect
from app import app, db

with app.app_context():
    tables = inspect(db.engine).get_table_names()
    print(tables)