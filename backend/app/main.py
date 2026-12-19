from fastapi import Depends, FastAPI
from sqlalchemy import select, text
from sqlalchemy.orm import Session

from app import models, schemas
from app.db import Base, engine, get_db

# Temporary: creates tables automatically. We will replace this with Alembic migrations in Phase 1.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="CodeSage API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/health/db")
def health_db(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {"db": "ok"}


@app.post("/sources", response_model=schemas.SourceOut, status_code=201)
def create_source(payload: schemas.SourceCreate, db: Session = Depends(get_db)):
    source = models.Source(name=payload.name, type=payload.type)
    db.add(source)
    db.commit()
    db.refresh(source)
    return source


@app.get("/sources", response_model=list[schemas.SourceOut])
def list_sources(db: Session = Depends(get_db)):
    stmt = select(models.Source).order_by(models.Source.created_at.desc())
    return db.scalars(stmt).all()