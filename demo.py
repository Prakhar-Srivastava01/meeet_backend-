from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
import uuid

app = FastAPI(
    title="English Learning Meet API",
    description="Backend API for an English learning video chat application",
    version="1.0.0"
)


# Data Models

class User(BaseModel):
    name: str
    email: str


class Room(BaseModel):
    room_name: str


class Message(BaseModel):
    username: str
    message: str


# Home Route

@app.get("/")
def home():
    return {
        "message": "Welcome to English Learning Meet API",
        "status": "running"
    }


# Health Check

# @app.get("/health")
# def health():
#     return {
#         "status": "healthy",
#         "time": datetime.now()
#     }


# Create User

@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "user": user
    }


# Create Room

@app.post("/rooms")
def create_room(room: Room):

    room_id = str(uuid.uuid4())[:8]

    return {
        "message": "Room created successfully",
        "room_id": room_id,
        "room_name": room.room_name
    }


# Join Room

@app.get("/rooms/{room_id}")
def join_room(room_id: str):

    return {
        "message": "Room found",
        "room_id": room_id,
        "status": "ready to join"
    }


# Send Message

@app.post("/messages")
def send_message(message: Message):

    return {
        "message": "Message received",
        "data": {
            "username": message.username,
            "text": message.message,
            "timestamp": datetime.now()
        }
    }