from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.data == b"CI/CD Pipeline is working fine broski" #
