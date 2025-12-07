from sqlalchemy.orm import Session
from typing import Optional
from app import models, schemas
from datetime import datetime


def find_lead_by_identifiers(db: Session, external_id: Optional[str], phone: Optional[str], email: Optional[str]) -> Optional[models.Lead]:
    query = db.query(models.Lead)
    if external_id:
        lead = query.filter(models.Lead.external_id == external_id).first()
        if lead:
            return lead
    if phone:
        lead = query.filter(models.Lead.phone == phone).first()
        if lead:
            return lead
    if email:
        lead = query.filter(models.Lead.email == email).first()
        if lead:
            return lead
    return None


def create_lead(db: Session, lead_in: schemas.LeadCreate) -> models.Lead:
    lead = models.Lead(
        external_id=lead_in.external_id,
        phone=lead_in.phone,
        email=lead_in.email,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(lead)
    db.commit()
    db.refresh(lead)
    return lead


def get_or_create_lead(db: Session, lead_in: schemas.LeadCreate) -> models.Lead:
    lead = find_lead_by_identifiers(db, lead_in.external_id, lead_in.phone, lead_in.email)
    if lead:
        return lead
    return create_lead(db, lead_in)


def list_leads(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Lead).offset(skip).limit(limit).all()
