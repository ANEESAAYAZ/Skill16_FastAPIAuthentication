from argon2 import PasswordHasher
import jwt
from typing import Optional
from fastapi import Header,HTTPException,status

psw_hasher = PasswordHasher()

secret_key = "sdfsfsdgdfgdrgfgfhfgh_2026_secure_key"
def hash_password(password: str) -> str:    
    return psw_hasher.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    try:
        return psw_hasher.verify(hashed_password, password)
    except Exception as e:
        print("Password verification failed:", e)
        return False

# Generate JWT token
def generate_jwt_token(user_id: int) -> str:
    payload = {"user_id": user_id}
    token = jwt.encode(payload, secret_key, algorithm="HS256")
    return token

# Verify token
def verify_jwt_token(token: str) -> int:
    try:
        payload = jwt.decode(token,secret_key,algorithms=["HS256"])
        return payload["user_id"]
    except:
        return None
    
# Get current user
async def get_current_user(Authorization: Optional[str] = Header(None)) -> int:
    if Authorization is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")

    if not Authorization.startswith("Bearer"):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Not Authenticated")
    
    scheme,token=Authorization.split()
    if scheme.lower()!="bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid Token")

    current_user_id=verify_jwt_token(token)
    if current_user_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="invalid Token")

    return current_user_id

    #i 

