import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# Elementary-style safety check
if not DATABASE_URL:
    raise ValueError("\n\n❌ ERROR: I cannot find your .env file! Make sure it is named exactly '.env' and NOT '.env.txt'\n")

if "localhost" in DATABASE_URL:
    raise ValueError("\n\n❌ ERROR: Your .env file is still pointing to 'localhost'. You must replace it with your long web link from Neon.tech!\n")

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()