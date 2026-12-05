import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    assert response.status_code == 200

    data = response.json()

    assert data["userId"] == 1
    assert data["id"] == 1
    assert data["title"] != ""
    assert data["body"] != ""


@pytest.mark.parametrize("post_id", [9999, 10000, 12345])
def test_get_nonexistent_post(post_id):
    response = requests.get(
        f"{BASE_URL}/posts/{post_id}",
        timeout=10
    )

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

def test_response_headers():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    assert response.status_code == 200
    assert "application/json" in response.headers["Content-Type"]

def test_response_time():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    response_time = response.elapsed.total_seconds()

    print(f"Response time: {response_time:.3f} seconds")

    assert response.status_code == 200
    assert response_time >= 0

def test_get_post_with_invalid_id():
    response = requests.get(f"{BASE_URL}/posts/abc", timeout=10)

    assert response.status_code == 404

def test_nonexistent_post_has_empty_response():
    response = requests.get(f"{BASE_URL}/posts/9999", timeout=10)

    assert response.status_code == 404
    assert response.json() == {}

def test_connection_error_handling(monkeypatch):
    def mock_get(*args, **kwargs):
        raise requests.exceptions.ConnectionError("Connection failed")

    monkeypatch.setattr(requests, "get", mock_get)

    with pytest.raises(requests.exceptions.ConnectionError):
        requests.get(f"{BASE_URL}/posts/1", timeout=10)

def test_post_fields_are_not_blank():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)

    data = response.json()

    assert data["title"].strip() != ""
    assert data["body"].strip() != ""

def test_update_post():
    payload = {
        "id": 1,
        "title": "Updated API test",
        "body": "Testing PUT request",
        "userId": 1
    }

    response = requests.put(
        f"{BASE_URL}/posts/1",
        json=payload,
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]

def test_patch_post():
    payload = {
        "title": "Patched API test"
    }

    response = requests.patch(
        f"{BASE_URL}/posts/1",
        json=payload,
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["id"] == 1

def test_delete_post():
    response = requests.delete(
        f"{BASE_URL}/posts/1",
        timeout=10
    )

    assert response.status_code == 200
    assert response.json() == {}