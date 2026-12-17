from app.app import app

def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert response.data.decode() == "Welcome to Local DevOps Project!"
def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}
def test_version():
    response = app.test_client().get("/version")
    assert response.status_code == 200
    assert response.json == {"version": "1.0.0"}
