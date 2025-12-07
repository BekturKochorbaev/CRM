from sqlalchemy.orm import Session
from typing import Optional, List
from datetime import datetime

from app import models, schemas
from app.crud import leads as leads_crud, operators as ops_crud, sources as sources_crud
from app.services import distribution


def create_contact(db: Session, data: schemas.ContactCreate):

    lead_in = schemas.LeadCreate(
        external_id=data.external_id,
        phone=data.phone,
        email=data.email
    )
    lead = leads_crud.get_or_create_lead(db, lead_in)

    source = sources_crud.get_source(db, data.source_id)
    if not source:
        raise ValueError("Source not found")

    source_ops = db.query(models.SourceOperator).filter(models.SourceOperator.source_id == source.id).all()

    eligible = []
    for so in source_ops:
        op = db.query(models.Operator).filter(models.Operator.id == so.operator_id).first()
        if not op:
            continue
        if not op.is_active:
            continue
        if op.current_load >= op.load_limit:
            continue
        so.operator = op
        eligible.append(so)

    chosen_so = distribution.choose_operator_by_weight(eligible)
    chosen_operator_id = chosen_so.operator_id if chosen_so else None

    contact = models.Contact(
        lead_id=lead.id,
        source_id=source.id,
        operator_id=chosen_operator_id,
        message=data.message,
        created_at=datetime.utcnow()
    )
    db.add(contact)
    db.commit()
    db.refresh(contact)

    if chosen_operator_id:
        op = ops_crud.get_operator(db, chosen_operator_id)
        if op:
            ops_crud.increment_load(db, op)

    return contact


def list_contacts(db: Session, skip: int = 0, limit: int = 100) -> List[models.Contact]:
    return db.query(models.Contact).offset(skip).limit(limit).all()


def get_contacts_by_lead(db: Session, lead_id: int) -> List[models.Contact]:
    return db.query(models.Contact).filter(models.Contact.lead_id == lead_id).all()
