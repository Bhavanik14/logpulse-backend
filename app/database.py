from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.config import settings

# Create the database connection engine
engine = create_engine(settings.DATABASE_URL)

# Create a session factory for database transactions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """
    Dependency injector to safely open and close database connections per request.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
