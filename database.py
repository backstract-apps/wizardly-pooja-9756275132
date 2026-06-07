

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-c4bf1ef08e674c869c0111e3b8ad85e2-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA4MjM1NDQsInAiOnsicm9hIjp7Im5zIjpbIjAxOWVhMTVhLWM4MDEtN2ZmZC1iYmMyLTY3ZjVkMjg3MWQyMyJdfSwicnciOnsibnMiOlsiMDE5ZWExNWEtYzgwMS03ZmZkLWJiYzItNjdmNWQyODcxZDIzIl19fSwicmlkIjoiYjhlY2JjY2ItOWQwZi00ZDkzLWJjYzYtNWYzM2U4MGFmMDI0In0.XrdnKzAGVHDCeBdUthzDF4t7I_HY4zS-2trABE31gH0KGyE3wrn-5VhV63g-f9G0VLzpDsLUIDv3l9blppJ8AA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

