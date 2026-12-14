from app import app

def test_health():
    client = app.test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"

def test_plan_validation():
    client = app.test_client()
    response = client.post("/api/plan", json={"city":"Cairo","budget":"bad","available_time":3})
    assert response.status_code == 400
