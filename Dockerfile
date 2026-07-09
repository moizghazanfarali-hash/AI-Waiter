# Base image - Python 3.11 slim version
FROM python:3.11-slim

# Working directory set karte hain
WORKDIR /app

# System dependencies install karte hain
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# requirements.txt ko container mein copy karte hain
COPY requirements.txt .

# Dependencies install karte hain
RUN pip install --no-cache-dir -r requirements.txt

# Sare project files ko container mein copy karte hain
COPY . .

# Port 8000 expose karte hain (FastAPI server)
EXPOSE 8000

# Server start karne ke liye command
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
