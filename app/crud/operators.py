from sqlalchemy.orm import Session
from typing import List, Optional

from app import models, schemas


def create_operator(db: Session, op_in: schemas.OperatorCreate) -> models.Operator:
    op = models.Operator(
        name=op_in.name,
        is_active=op_in.is_active,
        load_limit=op_in.load_limit,
        current_load=0
    )
    db.add(op)
    db.commit()
    db.refresh(op)
    return op


def get_operator(db: Session, operator_id: int) -> Optional[models.Operator]:
    return db.query(models.Operator).filter(models.Operator.id == operator_id).first()


def list_operators(db: Session, skip: int = 0, limit: int = 100) -> List[models.Operator]:
    return db.query(models.Operator).offset(skip).limit(limit).all()


def update_operator(db: Session, operator_id: int, op_in: schemas.OperatorUpdate) -> Optional[models.Operator]:
    op = get_operator(db, operator_id)
    if not op:
        return None
    if op_in.name is not None:
        op.name = op_in.name
    if op_in.is_active is not None:
        op.is_active = op_in.is_active
    if op_in.load_limit is not None:
        op.load_limit = op_in.load_limit
    db.commit()
    db.refresh(op)
    return op


def increment_load(db: Session, operator: models.Operator) -> None:
    operator.current_load = operator.current_load + 1
    db.add(operator)
    db.commit()
    db.refresh(operator)


def decrement_load(db: Session, operator: models.Operator) -> None:
    operator.current_load = max(0, operator.current_load - 1)
    db.add(operator)
    db.commit()
    db.refresh(operator)
