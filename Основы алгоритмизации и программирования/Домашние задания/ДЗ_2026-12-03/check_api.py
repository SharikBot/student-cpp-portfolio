from fastapi.testclient import TestClient
from main import app
client=TestClient(app)
for title in ['Изучить FastAPI','Проверить список','']:
    r=client.post('/tasks',json={'title':title})
    print(r.status_code,r.json())
    assert r.status_code==(201 if title else 422)
assert len(client.get('/tasks').json())==2
print(client.get('/tasks').json())
