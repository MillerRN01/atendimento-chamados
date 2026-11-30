from sqlalchemy import Column, Integer, String, DateTime, Text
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
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
