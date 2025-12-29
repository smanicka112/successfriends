from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json()['status'] == 'ok'


def test_generate_placeholder():
    r = client.post('/api/generate', json={'prompt': 'test prompt'})
    assert r.status_code == 200
    data = r.json()
    assert data['prompt'] == 'test prompt'
    assert 'Placeholder' in data['message']
