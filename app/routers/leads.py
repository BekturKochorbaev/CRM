from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app import schemas
from app.crud import leads as leads_crud, contacts as contacts_crud

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[schemas.LeadSchema])
def list_leads(db: Session = Depends(get_db)):
    return leads_crud.list_leads(db)


@router.get("/{lead_id}/contacts", response_model=List[schemas.ContactSchema])
def lead_contacts(lead_id: int, db: Session = Depends(get_db)):
    return contacts_crud.get_contacts_by_lead(db, lead_id)
