

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0f24c9150c4641769e54f6a68e8a3e9a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzc5MDYwOTYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRmMzc1LWZhMDEtN2ZjZS05Yzc2LTRiNWJhNjk4YzNlNiJdfSwicnciOnsibnMiOlsiMDE5ZGYzNzUtZmEwMS03ZmNlLTljNzYtNGI1YmE2OThjM2U2Il19fSwicmlkIjoiNmJhYjBjZjktZjIwYi00N2RjLTk3NGMtYTI3NzQ2MDRhNWQwIn0.HUZRUhHc-SbL5ERQKrBVrWc12ZZhxADiPleXGbS2CT1ZfwaCYb9tau8-jxC11FptxrDh9fUWdykzYNWpuh5YAw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

