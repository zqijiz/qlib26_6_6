from fastapi.testclient import TestClient
from web_ui.backend.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Qlib Web UI Backend"}

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_run_task():
    config = "qlib_init:\n  provider_uri: '~/.qlib/qlib_data/cn_data'"
    response = client.post("/api/run_task", json={"config": config})
    assert response.status_code == 200
    assert response.json()["status"] == "success"

def test_run_task_invalid_yaml():
    config = "qlib_init: \n  - ["
    response = client.post("/api/run_task", json={"config": config})
    assert response.status_code == 400
