from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from .models import OperatorStatus, ContactStatus


class OperatorCreate(BaseModel):
    name: str
    is_active: Optional[bool] = True
    load_limit: Optional[int] = 5


class OperatorUpdate(BaseModel):
    name: Optional[str]
    is_active: Optional[bool]
    load_limit: Optional[int]


class OperatorSchema(BaseModel):
    id: int
    name: str
    is_active: bool
    load_limit: int
    current_load: int

    class Config:
        from_attributes = True


class LeadCreate(BaseModel):
    external_id: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None


class LeadSchema(BaseModel):
    id: int
    external_id: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class SourceOperatorCreate(BaseModel):
    operator_id: int
    weight: int


class SourceCreate(BaseModel):
    name: str
    description: Optional[str] = None
    operators: Optional[List[SourceOperatorCreate]] = None


class SourceOperatorSchema(BaseModel):
    id: int
    source_id: int
    operator_id: int
    weight: int

    class Config:
        from_attributes = True


class SourceSchema(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    operator_weights: Optional[List[SourceOperatorSchema]] = []

    class Config:
        from_attributes = True


class ContactCreate(BaseModel):
    lead_id: Optional[int] = None
    external_id: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None

    source_id: int
    message: Optional[str] = None


class ContactSchema(BaseModel):
    id: int
    lead_id: int
    source_id: int
    operator_id: Optional[int] = None
    message: Optional[str] = None
    status: ContactStatus
    created_at: datetime

    class Config:
        from_attributes = True


class LeadWithContactsSchema(LeadSchema):
    contacts: Optional[List[ContactSchema]] = []

    class Config:
        from_attributes = True


class OperatorWithStatsSchema(OperatorSchema):
    assigned_contacts_count: Optional[int] = 0

    class Config:
        from_attributes = True
