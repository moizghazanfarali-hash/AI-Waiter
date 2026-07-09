from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# 1. Chat History Model
class ChatHistory(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    session_id: str
    role: str  # 'system', 'user', ya 'ai'
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    
    class Config:
        populate_by_name = True

# 2. Order Model
class Order(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    session_id: str
    items: str  # E.g., "1x Pizza, 2x Burger"
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    status: str = Field(default="pending")  # pending, completed, cancelled
    
    class Config:
        populate_by_name = True