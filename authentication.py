#This will contain sign up and login functionality for the shop API

from fastapi import APIRouter, Depends, HTTPException, status
from database import get_db
from schemas import usersignup,userlogin
from models import User
from sqlalchemy.orm import Session
from security import hash_password,verify_password,generate_jwt_token

authentication_router = APIRouter()

@authentication_router.post("/signup")  #/signup is the endpoint for signing up a new user
async def signup(request: usersignup, db: Session = Depends(get_db)):
    hased_password = hash_password(request.password)
    print("hashed password: ", hased_password)

    # Check if the user already exists

    if user := db.query(User).filter(User.email == request.email).first():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User already exists"
        )
    new_user = User(
        full_name=request.full_name,
        email=request.email,
        hashed_password=hased_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"status": " success", "code": 200, "user_id": new_user.id}  

@authentication_router.post("/login")  #/signup is the endpoint for signing up a new user
async def login(request: userlogin, db: Session = Depends(get_db)):
    # Check if the user exists
    user = db.query(User).filter(User.email == request.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Invalid email or password"
        )
    # Verify the password
    if not verify_password(request.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    jwt_token=generate_jwt_token(user.id)
    return {"status": "successfully logged in", "code": 200, "user_id": user.id,"token":jwt_token}

   