from pydantic import BaseModel

# Jab customer chat karega, to backend ko ye do cheezein chahiye hongi
class ChatRequest(BaseModel):
    session_id: str
    user_message: str

# Jab hamiem database se order ka data manager ko dikhana hoga
class OrderResponse(BaseModel):
    id: str
    session_id: str
    items: str

    class Config:
        from_attributes = True  # Yeh SQLAlchemy ka data Pydantic mein badalne ke liye zaroori hai  