import sys, os
from fastapi.testclient import TestClient

# ensure repo root is on sys.path
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
	sys.path.insert(0, ROOT)

from app.main import app

client = TestClient(app)

print('GET /docs ->', client.get('/docs').status_code)
# try register
resp = client.post('/auth/register', json={'email':'test@example.com','password':'secret123','role':'user'})
print('POST /auth/register ->', resp.status_code, resp.text)
# try login
resp2 = client.post('/auth/login', json={'email':'test@example.com','password':'secret123','role':'user'})
print('POST /auth/login ->', resp2.status_code, resp2.text)
