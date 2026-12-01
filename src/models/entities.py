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
    source = Column(String, default="web")  # email, phone, whatsapp, web
    sector = Column(String, default="ti")  # financeiro, rh, almoxarifado, ti, vendas
    assignee = Column(String, default="")
    opened_by = Column(String, default="")
    resolution_hours = Column(Float, default=0.0)
    progress = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class TicketHistory(Base):
    __tablename__ = "ticket_history"
    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(Integer, index=True)
    status = Column(String, default="")
    note = Column(Text, default="")
    actor = Column(String, default="")
    created_at = Column(DateTime, default=datetime.utcnow)
