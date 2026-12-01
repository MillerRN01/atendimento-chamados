from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)
client.headers.update({"X-API-Key": "support-test-api-key"})


def test_health():
    r = client.get("/health")
    assert r.status_code == 200


def test_criar_e_triage_ticket():
    r = client.post("/tickets/", json={"subject": "Refund not received", "body": "I want reembolso", "customer": "jane"})
    assert r.status_code == 201
    tid = r.json()["id"]
    r2 = client.post(f"/tickets/{tid}/triage")
    assert r2.status_code == 200
    assert r2.json()["category"] == "billing"
    assert r2.json()["priority"] == "high"


def test_rotas_protegidas_rejeitam_sem_credencial():
    anonymous = TestClient(app)
    response = anonymous.get("/tickets/")
    assert response.status_code == 401


def test_resumo_de_chamados():
    response = client.get("/tickets/metrics/resumo")
    assert response.status_code == 200
    assert "por_status" in response.json()
