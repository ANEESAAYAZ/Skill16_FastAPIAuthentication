# This will have get_my_orders
from fastapi import APIRouter,HTTPException,Depends,status
from security import get_current_user

myorders_router = APIRouter()

@myorders_router.get("/my_orders")
async def get_my_orders(current_user_id:int=Depends(get_current_user)):
    return {"message": f"Orders for user {current_user_id}"}

