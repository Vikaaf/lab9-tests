import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post():
    response = requests.get(f"{BASE_URL}/posts/1")

    assert response.status_code == 200

    data = response.json()
    assert data["userId"] == 1
    assert "title" in data


def test_post_create():
    payload = {
        "title": "Отправляю пост",
        "body": "Текст поста",
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload)

    assert response.status_code == 201

    data = response.json()
    assert data["title"] == "Отправляю пост"


def test_put_update():
    payload = {
        "id": 1,
        "title": "Новый заголовок",
        "body": "Новый текст",
        "userId": 1
    }
    response = requests.put(f"{BASE_URL}/posts/1", json=payload)

    assert response.status_code == 200

    data = response.json()
    assert data["title"] == "Новый заголовок"