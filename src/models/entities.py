from sqlalchemy import Column, Integer, String, DateTime, Text, Float
from datetime import datetime
from src.database import Base


class Ticket(Base):
    __tablename__ = "tickets"
    id = Column(Integer, primary_key=True, index=True)
    subject = Column(String, nullable=False)
    body = Column(Text, default="")
    customer = Column(String, default="anonimo")
    priority = Column(String, default="medium")
    status = Column(String, default="open")
    category = Column(String, default="general")
    assignee = Column(String, default="")
    opened_by = Column(String, default="")
    resolution_hours = Column(Float, default=0.0)
    progress = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
