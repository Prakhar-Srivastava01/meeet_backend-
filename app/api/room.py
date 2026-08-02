from fastapi import APIRouter, HTTPException
from app.database.database import db
from app.schemas.room_schema import RoomCreate
from app.schemas.join_room_schema import JoinRoom
import uuid

router = APIRouter()

rooms_collection = db["rooms"]
messages_collection = db["messages"]

@router.post("/create-room")
def create_room(room: RoomCreate):

    room_id = str(uuid.uuid4())[:8]

    new_room = {
        "room_id": room_id,
        "room_name": room.room_name,
        "created_by": room.created_by,
        "participants": [],
        "status": "active"
    }

    rooms_collection.insert_one(new_room)

    return {
        "message": "Room Created Successfully",
        "room_id": room_id
    }


@router.post("/join-room")
def join_room(data: JoinRoom):

    room = rooms_collection.find_one({"room_id": data.room_id})

    if room is None:
        raise HTTPException(
            status_code=404,
            detail="Room Not Found"
        )

    rooms_collection.update_one(
        {"room_id": data.room_id},
        {
            "$addToSet": {
                "participants": data.user_email
            }
        }
    )

    return {
        "message": "Joined Successfully",
        "room_id": data.room_id,
        "participant": data.user_email
    }

@router.get("/room/{room_id}")
def get_room(room_id: str):

    room = rooms_collection.find_one(
        {"room_id": room_id},
        {"_id": 0}   # MongoDB ka _id hide karne ke liye
    )

    if room is None:
        raise HTTPException(
            status_code=404,
            detail="Room Not Found"
        )

    return room

@router.get("/chat-history/{room_id}")
def get_chat_history(room_id: str):

    print("Room ID:", room_id)
    room = rooms_collection.find_one({"room_id": room_id})

    if not room:
        raise HTTPException(
            status_code=404,
            detail="Room Not Found"
        )

    messages = list(
        messages_collection.find(
            {"room_id": room_id},
            {
                "_id": 0
            }
        )
    )

    print("Messages:", messages)

    return {
        "room_id": room_id,
        "messages": messages
    }