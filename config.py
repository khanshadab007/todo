import os
from urllib.parse import quote_plus
from dotenv import load_dotenv

class Config:
    DB_USER = os.getenv("MYSQL_USER")
    DB_PASS = os.getenv("MYSQL_PASSWORD", "")
    DB_HOST = os.getenv("MYSQL_HOST", "localhost")
    DB_NAME = os.getenv("MYSQL_DB")
    DB_PASS_ESCAPED = quote_plus(DB_PASS)
    SQLALCHEMY_DATABASE_URI = f"mysql://{DB_USER}:{DB_PASS_ESCAPED}@{DB_HOST}/{DB_NAME}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")

