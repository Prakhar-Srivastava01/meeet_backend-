from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.websocket.connection_manager import manager
from app.database.database import db
from app.utils.jwt_handler import verify_access_token
from datetime import datetime

router = APIRouter()

messages_collection = db["messages"]


@router.websocket("/ws/{room_id}")
async def websocket_endpoint(websocket: WebSocket, room_id: str):

    token = websocket.query_params.get("token")

    if not token:
        await websocket.close(code=1008)
        return

    payload = verify_access_token(token)

    if payload is None:
        await websocket.close(code=1008)
        return

    sender = payload["email"]

    await manager.connect(room_id, websocket)

    print(f"✅ {sender} joined room {room_id}")

    try:
        while True:

            data = await websocket.receive_text()

            print("📩 Received:", data)

            # Save in MongoDB
            await messages_collection.insert_one({
                "room_id": room_id,
                "sender": sender,
                "message": data,
                "timestamp": datetime.utcnow()
            })

            # Broadcast to everyone
            await manager.broadcast(
                room_id,
                f"{sender}: {data}"
            )

            print("✅ Broadcast Done")

    except WebSocketDisconnect:

        manager.disconnect(room_id, websocket)

        print(f"❌ {sender} left room {room_id}")