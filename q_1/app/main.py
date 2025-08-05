import os
from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from redis import Redis
from celery import Celery
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL")
DATABASE_SSL_MODE = os.getenv("DATABASE_SSL_MODE")

# Redis configuration
REDIS_URL = os.getenv("REDIS_URL")

# Initialize FastAPI app
app = FastAPI()

# SQLAlchemy setup
engine = create_engine(DATABASE_URL, connect_args={"sslmode": DATABASE_SSL_MODE})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Redis setup
redis_client = Redis.from_url(REDIS_URL)

# Celery setup
celery_app = Celery('tasks', broker=os.getenv("CELERY_BROKER_URL"))

@app.get("/")
def read_root():
    return {"message": "Welcome to the Restaurant Menu System"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id}

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Example of a background task
@celery_app.task
def add_item_to_redis(item_id):
    redis_client.set(item_id, "Item data for {}".format(item_id))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)