from sqlalchemy.orm import Session
from typing import List, Optional
from app import models, schemas


def create_source(db: Session, source_in: schemas.SourceCreate) -> models.Source:
    src = models.Source(
        name=source_in.name,
        description=source_in.description
    )
    db.add(src)
    db.commit()
    db.refresh(src)

    if source_in.operators:
        for op in source_in.operators:
            so = models.SourceOperator(
                source_id=src.id,
                operator_id=op.operator_id,
                weight=op.weight
            )
            db.add(so)
        db.commit()
    db.refresh(src)
    return src


def get_source(db: Session, source_id: int) -> Optional[models.Source]:
    return db.query(models.Source).filter(models.Source.id == source_id).first()


def list_sources(db: Session, skip: int = 0, limit: int = 100) -> List[models.Source]:
    return db.query(models.Source).offset(skip).limit(limit).all()


def set_operator_weight(db: Session, source_id: int, operator_id: int, weight: int) -> models.SourceOperator:
    so = db.query(models.SourceOperator).filter(
        models.SourceOperator.source_id == source_id,
        models.SourceOperator.operator_id == operator_id
    ).first()
    if so:
        so.weight = weight
    else:
        so = models.SourceOperator(source_id=source_id, operator_id=operator_id, weight=weight)
        db.add(so)
    db.commit()
    db.refresh(so)
    return so
