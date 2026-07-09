# AI Waiter - Docker Setup Guide

## Prerequisites
- Docker installed
- Docker Compose installed
- GROQ API key

## Quick Start

### Option 1: Using Docker Compose (Recommended)

```bash
# .env file update karo apni GROQ API key ke sath
# GROQ_API_KEY=your_actual_key

# Everything build aur run karo
docker-compose up --build

# Background mein run karne ke liye
docker-compose up -d --build
```

App automatically available hoga: **http://localhost:8000**

### Option 2: Manual Docker Build

```bash
# Image build karo
docker build -t ai-waiter:latest .

# Pehle MongoDB run karo
docker run -d \
  --name mongodb \
  -p 27017:27017 \
  -e MONGO_INITDB_ROOT_USERNAME=admin \
  -e MONGO_INITDB_ROOT_PASSWORD=password \
  mongo:latest

# Phir app run karo
docker run -d \
  --name waiter_app \
  -p 8000:8000 \
  -e MONGO_URL=mongodb://admin:password@localhost:27017 \
  -e DB_NAME=waiter_db \
  -e GROQ_API_KEY=your_api_key \
  --link mongodb \
  ai-waiter:latest
```

## Available Routes

- **GET `/`** - Frontend serve karta hai
- **POST `/chat`** - Chat aur orders process karte hain
- **GET `/orders`** - Saare orders dekhte hain

## Useful Commands

```bash
# Logs dekhne ke liye
docker-compose logs -f

# Specific service ke logs
docker-compose logs -f app
docker-compose logs -f mongodb

# Services stop karne ke liye
docker-compose down

# Volumes delete karne ke liye (data clear karne ke liye)
docker-compose down -v

# Container mein shell kholne ke liye
docker exec -it waiter_app bash
```

## Environment Variables

**.env file mein ye variables hone chahiye:**

```
GROQ_API_KEY=your_groq_api_key
MONGO_URL=mongodb://admin:password@localhost:27017
DB_NAME=waiter_db
```

## Troubleshooting

**MongoDB connection error:**
- MongoDB container properly started hai ya nahi check karo
- `docker-compose logs mongodb` dekhno

**Port already in use:**
```bash
# 8000 port change karna ho to docker-compose.yml mein change karo
ports:
  - "8001:8000"  # External:Internal
```

**Dependencies missing:**
```bash
# requirements.txt update karo phir rebuild karo
docker-compose build --no-cache app
docker-compose up
```
