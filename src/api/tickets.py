from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from typing import List, Literal, Optional
from datetime import datetime

from src.database import get_db
from src.models.entities import Ticket, TicketHistory

router = APIRouter(prefix="/tickets", tags=["tickets"])


class TicketIn(BaseModel):
    subject: str = Field(min_length=1, max_length=160)
    body: str = Field(default="", max_length=10000)
    customer: str = Field(default="anonimo", max_length=120)
    priority: Literal["low", "medium", "high", "critical"] = "medium"
    source: Literal["email", "phone", "whatsapp", "web", "chat"] = "web"
    sector: Literal["financeiro", "rh", "almoxarifado", "ti", "vendas", "juridico", "marketing"] = "ti"


class TicketOut(TicketIn):
    id: int
    status: str = "open"
    category: str = "general"
    assignee: str = ""
    opened_by: str = ""
    resolution_hours: float = 0.0
    progress: int = 0
    created_at: Optional[datetime] = None


@router.get("/", response_model=List[TicketOut])
def listar(status: Optional[str] = None, db: Session = Depends(get_db)):
    q = db.query(Ticket)
    if status:
        q = q.filter(Ticket.status == status)
    return q.order_by(Ticket.created_at.desc()).all()


@router.post("/", response_model=TicketOut, status_code=201)
def criar(t: TicketIn, db: Session = Depends(get_db)):
    obj = Ticket(**t.model_dump(), opened_by=t.customer, progress=10)
    db.add(obj)
    db.flush()
    db.add(TicketHistory(ticket_id=obj.id, status="open", note="Ticket criado", actor=t.customer))
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{tid}", response_model=TicketOut)
def obter(tid: int, db: Session = Depends(get_db)):
    obj = db.query(Ticket).filter(Ticket.id == tid).first()
    if not obj:
        raise HTTPException(404, "Ticket nao encontrado")
    return obj


@router.post("/{tid}/triage", response_model=TicketOut)
def triage(tid: int, db: Session = Depends(get_db)):
    obj = db.query(Ticket).filter(Ticket.id == tid).first()
    if not obj:
        raise HTTPException(404, "Ticket nao encontrado")
    text = (obj.subject + " " + obj.body).lower()
    if "refund" in text or "reembolso" in text or "cobranca" in text:
        obj.category = "billing"
        obj.priority = "high"
    elif "login" in text or "senha" in text or "acesso" in text:
        obj.category = "account"
    elif "erro" in text or "bug" in text:
        obj.category = "technical"
        obj.priority = "high"
    else:
        obj.category = "general"
    obj.assignee = "Agente IA"
    obj.progress = 40
    db.add(TicketHistory(ticket_id=obj.id, status=obj.status, note="Triagem automatica", actor="Agente IA"))
    db.commit()
    db.refresh(obj)
    return obj


@router.post("/{tid}/escalate", response_model=TicketOut)
def escalate(tid: int, db: Session = Depends(get_db)):
    obj = db.query(Ticket).filter(Ticket.id == tid).first()
    if not obj:
        raise HTTPException(404, "Ticket nao encontrado")
    obj.status = "escalated"
    obj.assignee = "Humano (N2)"
    obj.progress = 60
    db.add(TicketHistory(ticket_id=obj.id, status="escalated", note="Escalado para N2", actor="Agente IA"))
    db.commit()
    db.refresh(obj)
    return obj


@router.post("/{tid}/resolve", response_model=TicketOut)
def resolve(tid: int, db: Session = Depends(get_db)):
    obj = db.query(Ticket).filter(Ticket.id == tid).first()
    if not obj:
        raise HTTPException(404, "Ticket nao encontrado")
    obj.status = "resolved"
    obj.progress = 100
    obj.resolution_hours = 24.0
    db.add(TicketHistory(ticket_id=obj.id, status="resolved", note="Ticket resolvido", actor=obj.assignee or "Agente IA"))
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/metrics/por-prioridade")
def por_prioridade(db: Session = Depends(get_db)):
    from collections import Counter
    tickets = db.query(Ticket).all()
    c = Counter(t.priority for t in tickets)
    return [{"prioridade": k, "total": v} for k, v in c.items()]
@router.get("/metrics/por-canal")
def por_canal(db: Session = Depends(get_db)):
    from collections import Counter
    tickets = db.query(Ticket).all()
    c = Counter(t.source for t in tickets)
    return [{"canal": k, "total": v} for k, v in c.items()]


@router.get("/metrics/sla")
def sla(db: Session = Depends(get_db)):
    tickets = db.query(Ticket).all()
    resolvidos = [t for t in tickets if t.status == "resolved"]
    return {
        "total_tickets": len(tickets),
        "resolvidos": len(resolvidos),
        "taxa_resolucao": round(len(resolvidos) / len(tickets) * 100, 2) if tickets else 0,
        "tempo_medio_horas": round(sum(t.resolution_hours for t in resolvidos) / len(resolvidos), 2) if resolvidos else 0,
    }


@router.get("/config/opcoes")
def opcoes():
    return {
        "setores": ["financeiro", "rh", "almoxarifado", "ti", "vendas", "juridico", "marketing"],
        "origens": ["email", "phone", "whatsapp", "web", "chat"],
        "prioridades": ["low", "medium", "high", "critical"],
        "status": ["open", "resolved", "escalated"],
    }


@router.get("/{tid}/history")
def history(tid: int, db: Session = Depends(get_db)):
    items = db.query(TicketHistory).filter(TicketHistory.ticket_id == tid).order_by(TicketHistory.created_at).all()
    return [{"id": h.id, "status": h.status, "note": h.note, "actor": h.actor, "created_at": h.created_at} for h in items]
@router.get("/metrics/resumo")
def resumo(db: Session = Depends(get_db)):
    tickets = db.query(Ticket).all()
    by_status = {}
    by_category = {}
    for t in tickets:
        by_status[t.status] = by_status.get(t.status, 0) + 1
        by_category[t.category] = by_category.get(t.category, 0) + 1
    return {
        "total": len(tickets),
        "por_status": by_status,
        "por_categoria": by_category,
        "abertos": len([t for t in tickets if t.status == "open"]),
    }
