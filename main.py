from fastapi import FastAPI
from authentication import authentication_router
from database import Base, engine
from myorders import myorders_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(authentication_router)
app.include_router(myorders_router)

@app.get("/")
async def read_root():
    return {"message": "Shop API is running!"}