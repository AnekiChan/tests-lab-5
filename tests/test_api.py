import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_user_success():
    """Проверка получения пользователя с ID=1"""
    response = requests.get(f"{BASE_URL}/users/1")

    assert response.status_code == 200, f"Полученный статус: {response.status_code}"

    assert "application/json" in response.headers.get("Content-Type"), "Ответ не в формате JSON"

    data = response.json()
    assert isinstance(data, dict), "Ответ не является объектом JSON"
    assert data.get('id') == 1, f"Получен ID: {data.get('id')}"

    assert 'name' in data, "Отсутствует обязательное поле 'name'"
    assert isinstance(data.get('name'), str), "Поле 'name' не является строкой"

def test_create_user_success():
    """Проверка создания пользователя"""
    new_user_payload = {
        "name": "Polina",
        "username": "polina.love",
        "email": "polina@gmail.com"
    }

    response = requests.post(f"{BASE_URL}/users", json=new_user_payload)

    assert response.status_code == 201, f"Полученный статус: {response.status_code}"
    
    data = response.json()

    assert data.get('name') == new_user_payload['name'], "Имя не соответствует отправленному"
    assert 'id' in data, "В ответе отсутствует новый ID"
    assert isinstance(data.get('id'), int), "ID не является числом"


def test_update_user_success():
    """Проверка обновления пользователя с ID=1"""
    updated_user_payload = {
        "id": 1,
        "name": "Not Polina",
        "username": "not.polina.love",
        "email": "not_polina@gmail.com"
    }

    response = requests.put(f"{BASE_URL}/users/1", json=updated_user_payload)

    assert response.status_code == 200, f"Полученный статус: {response.status_code}"

    data = response.json()

    assert data.get('name') == updated_user_payload['name'], "Имя в ответе не соответствует обновленному"
    assert data.get('email') == updated_user_payload['email'], "Email в ответе не соответствует обновленному"
    assert data.get('id') == 1, "ID пользователя изменился после обновления"