from pymongo import MongoClient
from config import DB_URL, DB_NAME

client = MongoClient(DB_URL)
db = client[DB_NAME]

images_collection = db.images
