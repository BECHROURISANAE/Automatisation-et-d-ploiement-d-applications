from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_home():
 r=client.get("/"); assert r.status_code==200; assert r.json()["service"]=="devops-demo"
def test_health():
 r=client.get("/health"); assert r.status_code==200; assert r.json()=={"status":"healthy"}
def test_metrics():
 client.get("/health"); r=client.get("/metrics"); assert r.status_code==200; assert "http_requests_total" in r.text
