from fastapi import WebSocket

class ConnectionManager:

    def __init__(self):
        # room_id -> [websocket1, websocket2]
        self.active_connections = {}

    async def connect(self, room_id: str, websocket: WebSocket):
        await websocket.accept()

        if room_id not in self.active_connections:
            self.active_connections[room_id] = []

        self.active_connections[room_id].append(websocket)

        print(f"✅ Client Connected | Room: {room_id}")
        print(f"👥 Total Clients: {len(self.active_connections[room_id])}")

    def disconnect(self, room_id: str, websocket: WebSocket):

        if room_id in self.active_connections:
            if websocket in self.active_connections[room_id]:
                self.active_connections[room_id].remove(websocket)

                print(f"❌ Client Disconnected | Room: {room_id}")

                if len(self.active_connections[room_id]) == 0:
                    del self.active_connections[room_id]

    async def broadcast(self, room_id: str, message: str):

        connections = self.active_connections.get(room_id, [])

        print(f"📢 Broadcasting to {len(connections)} client(s)")
        print(f"📨 Message: {message}")

        for connection in connections:
            try:
                await connection.send_text(message)
                print("✅ Message Sent")

            except Exception as e:
                print("❌ Send Error:", e)
                self.disconnect(room_id, connection)


manager = ConnectionManager()