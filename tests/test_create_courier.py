import requests
import json
import allure
import data

class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    @allure.description('Проверка успешного создания курьера с передачей всех обязательных полей. Ожидаемый статус ответа - 201 , тело ответа - {"ok": True}')
    def test_create_courier_success(self, create_courier):
        courier_data = create_courier
        courier_json = json.dumps(courier_data)
        response = requests.post(data.url + data.create_courier, headers={"Content-Type": "application/json"}, data=courier_json)
        assert response.status_code == 201
        assert response.json() == {"ok": True}


    @allure.title('Создание курьера с использованными данными')
    @allure.description('Проверка создания уже зарегистрировавшегося курьера. Ожидаемый статус ответа - 409')
    def test_create_courier_duplicate_data(self):
        courier_data = {'login': data.login_exist,
                        'password': data.password_exist,
                        'firstName': data.firstName_exist}
        courier_json = json.dumps(courier_data)
        response = requests.post(data.url + data.create_courier, headers={'Content-Type': 'application/json'}, data=courier_json)
        assert response.status_code == 409


    @allure.title('Создание курьера без обязательного поля "login"')
    @allure.description('Проверка создания курьера с отсутствующим обязательным полем "login". Ожидаемый статус ответа - 400')
    def test_create_courier_without_login_field(self, create_courier):
        create_courier.pop('login')
        courier_json = json.dumps(create_courier)
        response = requests.post(data.url + data.create_courier, headers={'Content-Type': 'application/json'}, data=courier_json)
        assert response.status_code == 400


    @allure.title('Создание курьера без обязательного поля "password"')
    @allure.description('Проверка создания курьера с отсутствующим обязательным полем "password". Ожидаемый статус ответа - 400')
    def test_create_courier_without_password_field(self, create_courier):
        create_courier.pop('password')
        courier_json = json.dumps(create_courier)
        response = requests.post(data.url + data.create_courier, headers={'Content-Type': 'application/json'}, data=courier_json)
        assert response.status_code == 400


    @allure.title('Создание курьера с пустым обязательным полем "login"')
    @allure.description('Проверка создания курьера с пустым обязательным полем "login". Ожидаемый статус ответа - 400')
    def test_create_courier_with_empty_login_field(self, create_courier):
        create_courier['login'] = ''
        courier_json = json.dumps(create_courier)
        response = requests.post(data.url + data.create_courier, headers={'Content-Type': 'application/json'}, data=courier_json)
        assert response.status_code == 400


    @allure.title('Создание курьера с пустым обязательным полем "password"')
    @allure.description('Проверка создания курьера с пустым обязательным полем "password". Ожидаемый статус ответа - 400')
    def test_create_courier_with_empty_password_field(self, create_courier):
        create_courier['password'] = ''
        courier_json = json.dumps(create_courier)
        response = requests.post(data.url + data.create_courier, headers={'Content-Type': 'application/json'}, data=courier_json)
        assert response.status_code == 400



