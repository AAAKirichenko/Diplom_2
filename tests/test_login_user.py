import requests
import allure
from data import Url, DataForRegistration

class TestLoginUser:
    @allure.title('Тест вход под существующим логином')
    def test_login_user_success(self):
        response = requests.post(f'{Url.BASE_URL}{Url.LOGIN}', json=DataForRegistration.reg_data)
        response_json = response.json()
        assert response.status_code == 200
        assert response_json.get("success") is True
        assert "accessToken" in response_json
        assert "refreshToken" in response_json
        assert "user" in response_json

    @allure.title ('Тест неуспешного входа с неверными логином и паролем')
    def test_login_invalid_user_unsucces(self):
        response = requests.post(f'{Url.BASE_URL}{Url.LOGIN}', json=DataForRegistration.reg_data_invalid)
        response_json = response.json()
        assert response.status_code == 401
        assert response_json.get("success") is False
        assert response_json.get("message") == "email or password are incorrect"