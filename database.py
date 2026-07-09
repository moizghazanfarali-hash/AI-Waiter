import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

# .env file se MongoDB URL uthayenge
MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "waiter_db")

# MongoDB client banate hain
client = MongoClient(MONGO_URL)
database = client[DB_NAME]

# Collections define karte hain
chat_history_collection = database["chat_history"]
orders_collection = database["orders"]

# Connection check aur indexes create karte hain
def init_db():
    try:
        # Connection test karte hain
        client.admin.command('ping')
        print("✓ MongoDB se successfully connect ho gaye!")
        
        # Indexes banate hain taake queries fast ho
        chat_history_collection.create_index([("session_id", 1)])
        orders_collection.create_index([("session_id", 1)])
        
    except Exception as e:
        print(f"✗ MongoDB connection error: {e}")

# Database se connection get karne ka function (FastAPI dependency ke liye)
def get_db():
    return database