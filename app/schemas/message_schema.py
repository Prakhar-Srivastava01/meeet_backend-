from pydantic import BaseModel

class Message(BaseModel):
    room_id: str
    sender: str
    message: str