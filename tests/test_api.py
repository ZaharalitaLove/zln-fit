from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/api/health").json() == {"status":"ok"}

def test_recommend_happy_path():
    body = {
        "card_corners": [[0, 0], [428, 0], [428, 269.9], [0, 269.9]],
        "nails": {"index": [[100, 100], [162, 100]]},  # about 12.4 mm
    }
    r = client.post("/api/recommend",json=body)
    assert r.status_code == 200
    assert r.json()["results"][0]["finger"]=="index"
    
def test_recommend_needs_four_corners():
    body = {"card_corners": [[0, 0], [1, 0], [1, 1]], "nails": {"index": [[0, 0], [1, 0]]}}
    
    assert client.post("/api/recommend", json=body).status_code == 422