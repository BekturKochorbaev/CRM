from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app import schemas
from app.crud import sources as sources_crud

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.SourceSchema)
def create_source(src_in: schemas.SourceCreate, db: Session = Depends(get_db)):
    return sources_crud.create_source(db, src_in)


@router.get("/", response_model=List[schemas.SourceSchema])
def list_sources(db: Session = Depends(get_db)):
    return sources_crud.list_sources(db)
