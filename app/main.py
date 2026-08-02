from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database.database import db
from app.api.auth import router as auth_router
from app.api.room import router as room_router


from app.api.websocket import router as websocket_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(room_router)
app.include_router(websocket_router)



@app.get("/")
def home():
    return {
        "message": "Backend Running" , 
        "database": db.name
    }

