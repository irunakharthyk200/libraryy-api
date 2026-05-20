class TestBooks:

    def test_create_book(self, client):

        response = client.post("/api/books", json={
            "title": "Harry Potter",
            "created_by": "Rowling"
        })

        assert response.status_code == 201

    def test_create_book_default_status(self, client):

        response = client.post("/api/books", json={
            "title": "Test Book",
            "created_by": "Ім'я Прізвище",
        })

        data = response.get_json()

        assert response.status_code == 201
        assert data["status"] == "available"

def test_new_book(self, client):

    response = client.post("/api/books", json={
        "title": "New Book",
        "created_by": "Test"
    })

    assert response.status_code == 201