from app import app


def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert "message" in response.json
    assert "hostname" in response.json


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.data == b"OK"


def test_work():
    client = app.test_client()
    response = client.get("/work")

    assert response.status_code == 200
    assert "result" in response.json