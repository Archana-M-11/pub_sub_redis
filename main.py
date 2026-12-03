from fastapi import FastAPI
import redis.asyncio as redis
from dotenv import load_dotenv
import os

load_dotenv()
app=FastAPI()
from pydantic import BaseModel

REDIS_URL = os.getenv("REDIS_URL")
r=redis.from_url(
    REDIS_URL,
    decode_responses=True
)

# pydantic models
class MessageRequest(BaseModel):
    message: str

# routes
@app.get('/')
def home():
    return{
        "message":'welcome'
    }

@app.get('/redis-test')
async def redis_test():
    await r.set("message","redis connected")
    val=await r.get("message")
    return{
        "redis_response":val
    }

@app.post("/publish")
async def publish_message(data: MessageRequest):
    await r.publish("noti", data.message)

    return {
        "status": "Message published", 
        "message": data.message
        }