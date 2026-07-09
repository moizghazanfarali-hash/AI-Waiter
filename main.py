import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # CORS ke liye import
from fastapi.responses import HTMLResponse          # HTML serve karne ke liye
from database import get_db, init_db
from models import ChatHistory, Order
from schemas import ChatRequest, OrderResponse
from agent import llm, get_chat_history_from_db, save_order_to_db, save_chat_to_db

# Server start hote hi MongoDB se connection check karo
init_db()

app = FastAPI(title="AI Waiter Agent Backend")

# CORS MIDDLEWARE: Frontend ko backend se baat karne ki ijazat dena
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Real production mein hum specific domains likhte hain
    allow_credentials=True,
    allow_methods=["*"],  # GET, POST, OPTIONS sab allow karne ke liye
    allow_headers=["*"],
)

# 1. FRONTEND ROUTE: Index HTML file serve karne ke liye
@app.get("/", response_class=HTMLResponse)
def read_root():
    try:
        with open("templates/index.html", "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Frontend HTML file not found in templates folder")

# 2. CUSTOMER ROUTE: Chat karne aur Order generate karne ke liye
@app.post("/chat")
def chat_with_waiter(request: ChatRequest, db = Depends(get_db)):
    messages = get_chat_history_from_db(db, request.session_id)
    
    from langchain_core.messages import HumanMessage
    messages.append(HumanMessage(content=request.user_message))
    
    response = llm.invoke(messages)
    ai_response_text = response.content
    
    # Chat history MongoDB mein save karte hain
    save_chat_to_db(db, request.session_id, "user", request.user_message)
    save_chat_to_db(db, request.session_id, "ai", ai_response_text)
    
    if "[ORDER:" in ai_response_text:
        try:
            start_idx = ai_response_text.find("[ORDER:") + len("[ORDER:")
            end_idx = ai_response_text.find("]", start_idx)
            order_items = ai_response_text[start_idx:end_idx].strip()
            
            save_order_to_db(db, request.session_id, order_items)
        except Exception as e:
            print(f"Order parsing error: {e}")
            
    return {"response": ai_response_text}

# 3. MANAGER ROUTE: Saare orders dekhne ke liye
@app.get("/orders", response_model=list[OrderResponse])
def get_all_orders(db = Depends(get_db)):
    orders_collection = db["orders"]
    orders = list(orders_collection.find())
    
    # MongoDB documents ko Pydantic models mein convert karte hain
    response_orders = []
    for order in orders:
        response_orders.append(OrderResponse(
            id=str(order["_id"]),
            session_id=order["session_id"],
            items=order["items"]
        ))
    
    return response_orders