from sqlalchemy import (
    Integer, String, Boolean, DateTime, ForeignKey, Text, Enum as SAEnum
)
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime
from enum import Enum as PyEnum
from typing import Optional, List

from .database import Base


class OperatorStatus(str, PyEnum):
    active = "active"
    inactive = "inactive"


class Operator(Base):
    __tablename__ = "operators"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    load_limit: Mapped[int] = mapped_column(Integer, default=5, nullable=False)
    current_load: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    source_weights: Mapped[List["SourceOperator"]] = relationship(
        "SourceOperator", back_populates="operator", cascade="all, delete-orphan"
    )
    contacts: Mapped[List["Contact"]] = relationship("Contact", back_populates="operator")


class Lead(Base):
    __tablename__ = "leads"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    external_id: Mapped[Optional[str]] = mapped_column(String(200), nullable=True, index=True)
    phone: Mapped[Optional[str]] = mapped_column(String(50), nullable=True, index=True)
    email: Mapped[Optional[str]] = mapped_column(String(200), nullable=True, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    contacts: Mapped[List["Contact"]] = relationship("Contact", back_populates="lead")


class Source(Base):
    __tablename__ = "sources"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True, index=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    operator_weights: Mapped[List["SourceOperator"]] = relationship(
        "SourceOperator", back_populates="source", cascade="all, delete-orphan"
    )
    contacts: Mapped[List["Contact"]] = relationship("Contact", back_populates="source")


class SourceOperator(Base):
    """
    Связующая таблица: какой оператор обслуживает источник и с каким весом.
    """
    __tablename__ = "source_operators"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    source_id: Mapped[int] = mapped_column(ForeignKey("sources.id"), nullable=False, index=True)
    operator_id: Mapped[int] = mapped_column(ForeignKey("operators.id"), nullable=False, index=True)
    weight: Mapped[int] = mapped_column(Integer, default=10, nullable=False)  # чем больше — тем больше доля трафика

    source: Mapped["Source"] = relationship("Source", back_populates="operator_weights")
    operator: Mapped["Operator"] = relationship("Operator", back_populates="source_weights")


class ContactStatus(str, PyEnum):
    open = "open"
    closed = "closed"
    in_progress = "in_progress"


class Contact(Base):
    __tablename__ = "contacts"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id"), nullable=False, index=True)
    source_id: Mapped[int] = mapped_column(ForeignKey("sources.id"), nullable=False, index=True)
    operator_id: Mapped[Optional[int]] = mapped_column(ForeignKey("operators.id"), nullable=True, index=True)
    message: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    status: Mapped[ContactStatus] = mapped_column(SAEnum(ContactStatus), default=ContactStatus.open, nullable=False)

    lead: Mapped["Lead"] = relationship("Lead", back_populates="contacts")
    source: Mapped["Source"] = relationship("Source", back_populates="contacts")
    operator: Mapped[Optional["Operator"]] = relationship("Operator", back_populates="contacts")
