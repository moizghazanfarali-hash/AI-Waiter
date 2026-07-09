import os
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from models import ChatHistory, Order
from datetime import datetime

# LLM Setup
llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))

# 1. MongoDB se Chat History load karne aur save karne ka function
def get_chat_history_from_db(db, session_id: str):
    # System message pehle se tayyar karte hain
    messages = [
        SystemMessage(content="""You are a smart, polite, and professional restaurant waiter AI.
        Your tasks:
        - Welcome the customer warmly.
        - Suggest items from the MENU below.
        - Take orders accurately.
        - Keep your answers short, clear, and professional.

        OUR MENU:
        Food Items:
        - Pizza - $10
        - Burger - $8
        - Pasta - $12
        - Sandwich - $6
        - Fries - $3

        Drinks:
        - Coke - $2
        - Sprite - $2
        - Mint Lemonade - $4
        - Mineral Water - $1

        STRICT RULES:
        1. If the customer asks for ANY item, food, or drink that is NOT listed in the MENU above (e.g., Biryani, Coffee, Ice cream, etc.), politely refuse them by saying that it is not available in our restaurant.
        2. CRITICAL: When the user confirms their final order (e.g., "bana do", "confirm", "order this", "done"), write exactly '[ORDER: item_names]' in your response so the system can catch it and save it to the database. For example: '[ORDER: 1x Pizza, 2x Coke]' .""")
    ]
    
    # MongoDB se purani chat nikalna
    chat_collection = db["chat_history"]
    db_history = list(chat_collection.find({"session_id": session_id}).sort("_id", 1))
    
    for row in db_history:
        if row["role"] == "user":
            messages.append(HumanMessage(content=row["content"]))
        elif row["role"] == "ai":
            messages.append(AIMessage(content=row["content"]))
            
    return messages

# 2. Order MongoDB mein save karne ka function
def save_order_to_db(db, session_id: str, items: str):
    orders_collection = db["orders"]
    new_order = {
        "session_id": session_id,
        "items": items,
        "status": "pending",
        "timestamp": datetime.utcnow()
    }
    result = orders_collection.insert_one(new_order)
    new_order["_id"] = result.inserted_id
    return new_order

# 3. Chat message MongoDB mein save karne ka function
def save_chat_to_db(db, session_id: str, role: str, content: str):
    chat_collection = db["chat_history"]
    chat_doc = {
        "session_id": session_id,
        "role": role,
        "content": content,
        "timestamp": datetime.utcnow()
    }
    result = chat_collection.insert_one(chat_doc)
    return result.inserted_id