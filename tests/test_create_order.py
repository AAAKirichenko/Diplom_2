import allure
import requests
from data import Url, DataForRegistration, DataForIngredients


class TestCreateOrder:
    @allure.title('Тест успешного cоздания заказа с авторизацией')
    def test_create_order_with_auth_success(self):
        auth_response = requests.post(f'{Url.BASE_URL}{Url.LOGIN}', json=DataForRegistration.reg_data)
        auth_token = auth_response.json().get("accessToken")
        headers = {'Authorization': auth_token}
        order_data = {"ingredients": DataForIngredients.ingredients}
        response = requests.post(f'{Url.BASE_URL}{Url.ORDERS}', json=order_data, headers=headers)
        assert response.status_code == 200 and response.json().get("success") is True

    @allure.title('Тест успешного создания заказа без авторизации')
    def test_create_order_without_auth_success(self):
        order_data = {"ingredients": DataForIngredients.ingredients}
        response = requests.post(f'{Url.BASE_URL}{Url.ORDERS}', json=order_data)
        assert response.status_code == 200

    @allure.title('тест успешного создания заказа с ингредиентами')
    def test_create_order_with_ingredients_success(self):
        order_data = {"ingredients": DataForIngredients.ingredients}
        response = requests.post(f'{Url.BASE_URL}{Url.ORDERS}', json=order_data)
        assert response.status_code == 200 and response.json().get("success") is True

    @allure.title('Тест неуспешного создания заказа без ингредиентов')
    def test_create_orger_without_ingredients_unsuccess(self):
        order_data = {}
        response = requests.post(f'{Url.BASE_URL}{Url.ORDERS}', json=order_data)
        assert response.status_code == 400 and response.json().get("success") is False

    @allure.title('Тест неуспешного создания заказа с неверным хешем ингредиентов')
    def test_create_order_with_incorreсt_unsuccess(self):
        order_data = {"ingredients": ["11111222222333333"]}
        response = requests.post(f'{Url.BASE_URL}{Url.ORDERS}', json=order_data)
        assert response.status_code == 500





