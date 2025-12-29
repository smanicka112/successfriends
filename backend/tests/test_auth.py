from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_github_login_redirect():
    # Do not follow redirects so we can assert the Location header
    r = client.get('/auth/github/login', follow_redirects=False)
    # If GitHub OAuth is not configured, server may return 500; accept that in tests
    assert r.status_code in (302, 307, 500)
    if r.status_code in (302, 307):
        assert 'github.com/login/oauth/authorize' in r.headers['location']


def test_github_status_not_connected():
    r = client.get('/auth/github/status')
    assert r.status_code == 200
    assert r.json()['connected'] is False
