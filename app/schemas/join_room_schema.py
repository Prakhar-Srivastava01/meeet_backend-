from pydantic import BaseModel

class JoinRoom(BaseModel):
    room_id: str
    user_email: str