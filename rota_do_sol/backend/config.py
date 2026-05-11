import os

class Config:
    PORT = 5000
    DEBUG = True
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/rota_do_sol")
