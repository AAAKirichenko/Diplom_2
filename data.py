class Url:
    BASE_URL = 'https://stellarburgers.nomoreparties.site'
    REGISTER_USER = '/api/auth/register'
    LOGIN = '/api/auth/login'
    USER = '/api/auth/user'
    ORDERS = '/api/orders'

class DataForRegistration:
    reg_data = {"email": "ADuma@gmail.com", "password": "123456", "name": "AlexanderDuma"}
    reg_data_without_password = {"email": "ADuma@gmail.com", "password": "", "name": "AlexanderDuma"}
    reg_data_invalid = {"email": "VGugo@gmail.com", "password": "111111"}

class DataForIngredients:
    ingredients = [
        "61c0c5a71d1f82001bdaaa6d",
        "61c0c5a71d1f82001bdaaa6f",
    ]





