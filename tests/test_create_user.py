import requests
import allure
from data import Url, DataForRegistration


class TestCreateUser:
    @allure.title("Тест неуспешного создания пользователя, который уже зарегистрирован")
    def test_create_existing_user_unsuccess(self):
        response = requests.post(f'{Url.BASE_URL}{Url.REGISTER_USER}', json=DataForRegistration.reg_data)
        expected_response = {"success": False, "message": "User already exists"}
        assert response.status_code == 403 and response.json() == expected_response

    @allure.title("Тест неуспешного создания пользователя с одним отсутствующим обязательным полем")
    def test_create_user_without_password_unsuccess(self):
        response = requests.post(f'{Url.BASE_URL}{Url.REGISTER_USER}', json=DataForRegistration.reg_data_without_password)
        expected_response = {"success": False,"message": "Email, password and name are required fields"}
        assert response.status_code == 403 and  response.json() == expected_response

    @allure.title("Тест успешного создания уникального пользователя")
    def test_create_unique_user_success(self, creature_unique_user):
        user_data = creature_unique_user
        auth_response = requests.post(f'{Url.BASE_URL}{Url.LOGIN}', json=user_data)
        auth_token = auth_response.json().get("accessToken")
        headers = {'Authorization': auth_token}
        response = requests.get(f'{Url.BASE_URL}{Url.USER}', headers=headers)
        assert response.status_code == 200 and response.json().get("user", {}).get("email") == user_data["email"]
