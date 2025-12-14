import os
from dotenv import load_dotenv

load_dotenv()

DEBUG = os.getenv("DEBUG", "false").lower() == "true"
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")

DB_URL = os.getenv("DB_URL", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "bhv_prototype")

UPLOAD_FOLDER = os.getenv("UPLOAD_FOLDER", "static/uploads")
FILE_SIZE = int(os.getenv("FILE_SIZE", 5))
