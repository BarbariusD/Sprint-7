import allure
import data
from conftest import login_courier


class TestLoginCourier:

    @allure.title('Успешная авторизация курьера')
    @allure.description('Проверка успешной авторизации курьера с передачей всех обязательных полей. Ожидаемый статус ответа - 200, в теле ответа присутствует "id"')
    def test_courier_login_success(self):
        courier_data = {'login': data.login_exist,
                        'password': data.password_exist}
        response = login_courier(courier_data)
        assert response.status_code == 200
        assert 'id' in response.json()


    @allure.title('Авторизация курьера с отсутствующим обязательным полем "password"')
    @allure.description('Проверка авторизации курьера с отсутствующим обязательным полем "password". Ожидаемый статус ответа - 400')
    def test_login_without_password_field(self):
        courier_data = {'password': data.password_exist}
        response = login_courier(courier_data)
        assert response.status_code == 400


    @allure.title('Авторизация курьера с отсутствующим обязательным полем "login"')
    @allure.description('Проверка авторизации курьера с отсутствующим обязательным полем "login". Ожидаемый статус ответа - 400')
    def test_login_without_login_field(self):
        courier_data = {'login': data.login_exist}
        response = login_courier(courier_data)
        assert response.status_code == 400


    @allure.title('Авторизация курьера с некорректным "login"')
    @allure.description('Проверка авторизации курьера с некорректным полем "login". Ожидаемый статус ответа - 404')
    def test_incorrect_login(self):
        courier_data = {'login': data.login_not_exist,
                        'password': data.password_exist}
        response = login_courier(courier_data)
        assert response.status_code == 404


    @allure.title('Авторизация курьера с некорректным "password"')
    @allure.description('Проверка авторизации курьера с некорректным полем "password". Ожидаемый статус ответа - 404')
    def test_incorrect_password(self):
        courier_data = {'login': data.login_exist,
                        'password': data.password_not_exist}
        response = login_courier(courier_data)
        assert response.status_code == 404


    @allure.title('Авторизация курьера с несуществующими "login" и "password"')
    @allure.description('Проверка авторизации курьера с несуществующими "login" и "password". Ожидаемый статус ответа - 404')
    def test_courier_data_not_exist(self):
        courier_data = {'login': data.login_not_exist,
                        'password': data.password_not_exist}
        response = login_courier(courier_data)
        assert response.status_code == 404


    @allure.title('Авторизация курьера с пустым обязательным полем "login"')
    @allure.description('Проверка авторизации курьера с пустым обязательным полем "login". Ожидаемый статус ответа - 400')
    def test_login_with_empty_login_field(self):
        courier_data = {'login': '',
                        'password': data.password_exist}
        response = login_courier(courier_data)
        assert response.status_code == 400            


    @allure.title('Авторизация курьера с пустым обязательным полем "password"')
    @allure.description('Проверка авторизации курьера с пустым обязательным полем "password". Ожидаемый статус ответа - 400')
    def test_login_with_empty_password_field(self):
        courier_data = {'login': data.login_exist,
                        'password': ''}
        response = login_courier(courier_data)
        assert response.status_code == 400