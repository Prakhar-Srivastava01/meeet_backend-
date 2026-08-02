from fastapi import APIRouter, Header , HTTPException
from app.schemas.user_schema import UserSignup
from app.utils.security import hash_password
from app.database.database import db
from app.schemas.login_schema import UserLogin
from app.utils.security import verify_password
from app.utils.jwt_handler import create_access_token
from app.utils.jwt_handler import create_access_token, verify_access_token

from fastapi import Depends
from app.utils.jwt_handler import verify_access_token


router = APIRouter()

users_collection = db["users"]




@router.post("/signup")
def signup(user: UserSignup):

    # Check if email already exists
    existing_user = users_collection.find_one({"email": user.email})

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")

    hashed_password = hash_password(user.password)

    new_user = {
        "name": user.name,
        "email": user.email,
        "password": hashed_password
    }

    result = users_collection.insert_one(new_user)

    return {
        "message": "User Registered Successfully",
        "user_id": str(result.inserted_id)
    }

@router.post("/login")
def login(user: UserLogin):

    db_user = db.users.find_one({"email": user.email})

    if not db_user:
        return {"message": "User Not Found"}

    if not verify_password(user.password, db_user["password"]):
        return {"message": "Invalid Password"}

    token = create_access_token(
        {
            "email": db_user["email"]
        }
    )

    return {
        "message": "Login Successful",
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "name": db_user["name"],
            "email": db_user["email"]
        }
    }

from fastapi import Request

from fastapi import Header

@router.get("/profile")
# def profile(Authorization: str = Header(...)):
#     return {
#         "token": Authorization
#     }

# @router.get("/profile")
# def profile(Authorization: str = Header(default=None)):
#     return {
#         "Authorization": Authorization
#     }

# @router.get("/profile")
# def profile(authorization: str = Header(default=None)):

#     print("Authorization Header:", authorization)

#     return {
#         "authorization": authorization
#     }
def profile(authorization: str = Header(default=None, alias="Authorization")):
    if authorization is None:
        return {
            "message": "Token Missing"
        }

    token = authorization.replace("Bearer ", "")

    payload = verify_access_token(token)

    if payload is None:
        return {
            "message": "Invalid Token"
        }

    return {
        "message": "Profile Access Granted",
        "user": payload
    }