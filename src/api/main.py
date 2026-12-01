import csv
import os
from pathlib import Path

from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

from config.settings import get_settings
from src.database import init_db, SessionLocal
from src.models.entities import Ticket
from src.api.tickets import router as tickets_router
from src.api.auth import router as auth_router

settings = get_settings()

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(name)s: %(message)s')
logger = logging.getLogger(__name__)

app = FastAPI(title=settings.app_name, debug=settings.debug)

origins = [o.strip() for o in settings.cors_origins.split(",")] if settings.cors_origins != "*" else []
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins if origins else ["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.middleware("http")
async def auth_guard(request: Request, call_next):
    if request.url.path in ("/health", "/", "/docs", "/openapi.json", "/auth/login"):
        return await call_next(request)
    if settings.api_key and request.headers.get("X-API-Key") == settings.api_key:
        return await call_next(request)
    auth = request.headers.get("Authorization", "")
    if auth.startswith("Bearer "):
        try:
            import jwt
            jwt.decode(auth[7:], os.getenv("JWT_SECRET", "change-me-in-production"), algorithms=["HS256"])
            return await call_next(request)
        except Exception:
            pass
    if not settings.api_key and not os.getenv("JWT_SECRET"):
        return await call_next(request)
    raise HTTPException(status_code=401, detail="Nao autorizado")


app.include_router(auth_router)
app.include_router(tickets_router)


def seed_data():
    db = SessionLocal()
    try:
        if db.query(Ticket).count() > 0:
            return
        csv_path = Path(__file__).resolve().parents[2] / "data" / "support_tickets.csv"
        if not csv_path.exists():
            return
        prio_map = {"low": "low", "medium": "medium", "high": "high", "critical": "critical"}
        status_map = {"open": "open", "closed": "resolved", "resolved": "resolved", "pending": "open"}
        with open(csv_path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            count = 0
            for row in reader:
                if count >= 200:
                    break
                priority = prio_map.get((row.get("Ticket Priority") or "").lower(), "medium")
                status = status_map.get((row.get("Ticket Status") or "").lower(), "open")
                source = (row.get("Ticket Channel") or "email").lower()
                if source not in ("email", "phone", "whatsapp", "web"):
                    source = "email"
                sectors = ["financeiro", "rh", "almoxarifado", "ti", "vendas"]
                sector = sectors[count % len(sectors)]
                ticket = Ticket(
                    subject=row.get("Ticket Subject") or "Sem assunto",
                    body=row.get("Ticket Description") or "",
                    customer=row.get("Customer Name") or "anonimo",
                    priority=priority,
                    status=status,
                    category=(row.get("Ticket Type") or "general").lower().replace(" ", "_"),
                    source=source,
                    sector=sector,
                    opened_by=row.get("Customer Name") or "anonimo",
                    assignee="Agente IA" if status != "open" else "",
                    progress=100 if status == "resolved" else (60 if status == "escalated" else 10),
                    resolution_hours=float(row.get("Resolution Hours") or 0) if row.get("Resolution Hours") else 0.0,
                )
                db.add(ticket)
                db.flush()
                db.add(TicketHistory(ticket_id=ticket.id, status=status, note="Ticket importado", actor="sistema"))
                count += 1
        db.commit()
        print(f"Seed de {count} tickets concluido.")
    finally:
        db.close()


@app.on_event("startup")
def on_startup():
    init_db()
    seed_data()


@app.get("/health")
def health():
    return {"status": "ok", "app": settings.app_name}


@app.get("/", response_class=HTMLResponse)
def root():
    return "<html><body style='font-family:sans-serif;padding:2rem'><h1>API online</h1><p>Documentacao em <a href='/docs'>/docs</a></p></body></html>"

