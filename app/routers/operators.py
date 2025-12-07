from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal
from app import schemas
from app.crud import operators as ops_crud

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=schemas.OperatorSchema)
def create_operator(op_in: schemas.OperatorCreate, db: Session = Depends(get_db)):
    return ops_crud.create_operator(db, op_in)


@router.get("/", response_model=List[schemas.OperatorSchema])
def list_operators(db: Session = Depends(get_db)):
    return ops_crud.list_operators(db)


@router.get("/{operator_id}", response_model=schemas.OperatorSchema)
def get_operator(operator_id: int, db: Session = Depends(get_db)):
    op = ops_crud.get_operator(db, operator_id)
    if not op:
        raise HTTPException(status_code=404, detail="Operator not found")
    return op


@router.patch("/{operator_id}", response_model=schemas.OperatorSchema)
def update_operator(operator_id: int, op_in: schemas.OperatorUpdate, db: Session = Depends(get_db)):
    op = ops_crud.update_operator(db, operator_id, op_in)
    if not op:
        raise HTTPException(status_code=404, detail="Operator not found")
    return op
