import pytest
import requests
from helpers import generate_user_data
from data import Url


@pytest.fixture
def creature_unique_user():
    user_data = generate_user_data()
    reg_response = requests.post(f'{Url.BASE_URL}{Url.REGISTER_USER}', json=user_data)
    response = requests.post(f'{Url.BASE_URL}{Url.LOGIN}', json={"email": user_data["email"], "password": user_data["password"], })
    access_token = response.json().get("accessToken")
    yield user_data
    requests.delete(f'{Url.BASE_URL}{Url.USER}', headers={"Authorization": access_token})

