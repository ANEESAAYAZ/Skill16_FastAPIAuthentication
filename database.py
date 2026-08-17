#This file will contain the database connection and models for the shop API and 
# get_db function to get the database session

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker     

# We are using postgresql as our database, so we need to install psycopg2 package. 
# Hostname: localhost, Port: 5432, Database name: shop_db, Username: postgres, Password: root

SQLALCHEMY_DATABASE_URL = "postgresql://postgres:root@localhost:5432/shop_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()