from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from dotenv import load_dotenv
import os

app = Flask(__name__)
app.config.from_object(Config)

# load environment variables from the .env file
load_dotenv()

# secret_key
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')

# db configurations
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DB_URI', 'sqlite:///bank.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

app.config['SQLALCHEMY_ENGINE_OPTIONS'] = {
    'connect_args': {'check_same_thread': False}
} if app.config['SQLALCHEMY_DATABASE_URI'].startswith('sqlite') else {}

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

from app.routes.root import *
from app.routes.user import *
from app.models.user import *

with app.app_context():
    db.create_all()