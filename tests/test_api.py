import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    assert response.status_code == 200

    data = response.json()

    assert data["userId"] == 1
    assert data["id"] == 1
    assert data["title"] != ""
    assert data["body"] != ""


def test_get_nonexistent_post():
    response = requests.get(f"{BASE_URL}/posts/9999", timeout=10)

    assert response.status_code == 404

def test_create_post():
    payload = {
        "title": "API autotest",
        "body": "Testing POST request",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload,
        timeout=10
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data    

def test_post_data_types():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    data = response.json()

    assert isinstance(data["id"], int)
    assert isinstance(data["userId"], int)
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)    