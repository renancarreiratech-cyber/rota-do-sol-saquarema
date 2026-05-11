from pymongo import MongoClient
from backend.config import Config

def get_db():
    client = MongoClient(Config.MONGO_URI)
    db = client.get_database()
    return db
