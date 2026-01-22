

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-476dfe84361d4e2aadff8ad91124ab68-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjkwNjQ0MTksInAiOnsicm9hIjp7Im5zIjpbIjRiMTk2OTViLWE0MTItNGQzZC05OTBkLTA5ZjVkYjQxY2E0ZSJdfSwicnciOnsibnMiOlsiNGIxOTY5NWItYTQxMi00ZDNkLTk5MGQtMDlmNWRiNDFjYTRlIl19fSwicmlkIjoiNDFkODJlMWMtZTBmOS00N2FhLWE1ZGEtNWRmYWQ1ZTcyM2UwIn0.U8cRUsv1XU8K6ikKM403qPpqhCtXelwVb5a3oyu_ipufbyaZMZP4Kk7MasjruqWQwLplww8u6fnazrHaP2u2BA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

