import allure
import data
from conftest import create_courier_post

class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    @allure.description('Проверка успешного создания курьера с передачей всех обязательных полей. Ожидаемый статус ответа - 201 , тело ответа - {"ok": True}')
    def test_create_courier_success(self, create_and_delete_courier):
        courier_data = create_and_delete_courier
        response = create_courier_post(courier_data)
        assert response.status_code == 201
        assert response.json() == {"ok": True}


    @allure.title('Создание курьера с использованными данными')
    @allure.description('Проверка создания уже зарегистрировавшегося курьера. Ожидаемый статус ответа - 409')
    def test_create_courier_duplicate_data(self):
        courier_data = {'login': data.login_exist,
                        'password': data.password_exist,
                        'firstName': data.firstName_exist}
        response = create_courier_post(courier_data)
        assert response.status_code == 409


    @allure.title('Создание курьера без обязательного поля "login"')
    @allure.description('Проверка создания курьера с отсутствующим обязательным полем "login". Ожидаемый статус ответа - 400')
    def test_create_courier_without_login_field(self, create_and_delete_courier):
        create_and_delete_courier.pop('login')
        response = create_courier_post(create_and_delete_courier)
        assert response.status_code == 400


    @allure.title('Создание курьера без обязательного поля "password"')
    @allure.description('Проверка создания курьера с отсутствующим обязательным полем "password". Ожидаемый статус ответа - 400')
    def test_create_courier_without_password_field(self, create_and_delete_courier):
        create_and_delete_courier.pop('password')
        response = create_courier_post(create_and_delete_courier)
        assert response.status_code == 400


    @allure.title('Создание курьера с пустым обязательным полем "login"')
    @allure.description('Проверка создания курьера с пустым обязательным полем "login". Ожидаемый статус ответа - 400')
    def test_create_courier_with_empty_login_field(self, create_and_delete_courier):
        create_and_delete_courier['login'] = ''
        response = create_courier_post(create_and_delete_courier)
        assert response.status_code == 400


    @allure.title('Создание курьера с пустым обязательным полем "password"')
    @allure.description('Проверка создания курьера с пустым обязательным полем "password". Ожидаемый статус ответа - 400')
    def test_create_courier_with_empty_password_field(self, create_and_delete_courier):
        create_and_delete_courier['password'] = ''
        response = create_courier_post(create_and_delete_courier)
        assert response.status_code == 400



