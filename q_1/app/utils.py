import os
import logging
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.exc import SQLAlchemyError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Base class for SQLAlchemy models
Base = declarative_base()

# Database session management
class Database:
    def __init__(self, db_url: str):
        self.engine = create_engine(db_url, pool_pre_ping=True)
        self.Session = sessionmaker(bind=self.engine)

    def get_session(self):
        session = self.Session()
        try:
            yield session
        except SQLAlchemyError as e:
            logger.error(f"Database error: {e}")
            session.rollback()
            raise
        finally:
            session.close()

# Load environment variables
def load_env_variables():
    try:
        from dotenv import load_dotenv
        load_dotenv()
        logger.info("Environment variables loaded successfully.")
    except Exception as e:
        logger.error(f"Failed to load environment variables: {e}")

# Health check function
def health_check():
    try:
        db_url = os.getenv("DATABASE_URL")
        if db_url:
            logger.info("Database URL found.")
            return True
        else:
            logger.warning("Database URL not found.")
            return False
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return False

# Function to create database tables
def create_tables():
    try:
        Base.metadata.create_all(bind=Database(os.getenv("DATABASE_URL")).engine)
        logger.info("Database tables created successfully.")
    except Exception as e:
        logger.error(f"Failed to create tables: {e}")

# Function to drop database tables
def drop_tables():
    try:
        Base.metadata.drop_all(bind=Database(os.getenv("DATABASE_URL")).engine)
        logger.info("Database tables dropped successfully.")
    except Exception as e:
        logger.error(f"Failed to drop tables: {e}")