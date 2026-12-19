from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_book_in_stock():
    response = client.get("/books/978-0141439518")
    assert response.status_code == 200
    assert response.json()["in_stock"] is True

def test_unknown_book_returns_404():
    assert client.get("/books/000").status_code == 404