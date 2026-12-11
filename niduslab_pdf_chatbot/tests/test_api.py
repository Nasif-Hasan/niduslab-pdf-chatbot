from fastapi.testclient import TestClient
from src.main import app
client=TestClient(app)
def test_health():
 r=client.get('/health'); assert r.status_code==200
def test_empty_question_rejected():
 r=client.post('/ask',json={'question':'   '}); assert r.status_code==422
def test_missing_question_rejected():
 r=client.post('/ask',json={}); assert r.status_code==422
def test_response_contract():
 r=client.post('/ask',json={'question':'What is ridge regression?'}); assert r.status_code==200; d=r.json(); assert set(d)=={'answer','sources'}
