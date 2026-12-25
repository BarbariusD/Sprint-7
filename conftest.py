import pytest
import requests
import json
import data
import allure
from random import randint
from faker import Faker

fake = Faker()


@allure.step ('Генерация данных для создания курьера')
def generate_courier_data():
    courier_data = {'login': f'test_test_courier_{randint(1000,9999)}',
                    'password': fake.password(), 
                    'firstName': fake.first_name()}
    return courier_data


@pytest.fixture
def create_courier():
    courier_data = generate_courier_data()
    yield courier_data


@allure.step ('Авторизация курьера')
def login_courier(courier_data):
    courier_json = json.dumps(courier_data)
    response = requests.post(data.url + data.login_courier, headers={"Content-Type": "application/json"}, data=courier_json)
    return response
