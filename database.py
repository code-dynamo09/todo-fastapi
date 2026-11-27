import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import Boolean, Column, String, create_engine, MetaData
from sqlalchemy.orm import declarative_base, sessionmaker
from urllib.parse import quote_plus

load_dotenv()

raw_password = os.getenv('DB_PASSWORD')
if raw_password is None:
    raise RuntimeError("DB_PASSWORD is missing from the environment")
password = quote_plus(raw_password)


CONNECTION_STRING = f"mysql+pymysql://root:{password}@localhost:3306/todo_fastapi"

engine = create_engine(CONNECTION_STRING)
MetaData = MetaData()

SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

Base = declarative_base()


# Dependency to inject a database session into routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        

