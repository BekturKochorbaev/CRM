from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app import schemas
from app.crud import contacts as contacts_crud

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.ContactSchema)
def create_contact(payload: schemas.ContactCreate, db: Session = Depends(get_db)):
    try:
        contact = contacts_crud.create_contact(db, payload)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return contact


@router.get("/", response_model=List[schemas.ContactSchema])
def list_contacts(db: Session = Depends(get_db)):
    return contacts_crud.list_contacts(db)
