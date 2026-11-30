from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)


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
