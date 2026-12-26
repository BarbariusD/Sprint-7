import pytest
import requests
import json
import data
import allure
import generators


@pytest.fixture
def create_and_delete_courier():
    courier_data = generators.generate_courier_data()
    courier_data_delete = courier_data.copy()

    yield courier_data

    response = login_courier(courier_data_delete)

    if response.status_code == 200:
        courier_id = response.json()['id']
        requests.delete(data.url + data.delete_courier.format(courier_id=courier_id))


@allure.step ('Авторизация курьера')
def login_courier(courier_data):
    courier_json = json.dumps(courier_data)
    response = requests.post(data.url + data.login_courier, headers={"Content-Type": "application/json"}, data=courier_json)
    return response


@allure.step('Создание курьера')
def create_courier_post(courier_data):
    courier_json = json.dumps(courier_data)
    response = requests.post(data.url + data.create_courier, headers={"Content-Type": "application/json"}, data=courier_json)
    return response


@allure.step('Создание заказа')
def create_order_post(order_data):
    order_data_json = json.dumps(order_data)
    response = requests.post(data.url + data.create_order, headers={'Content-Type': 'application/json'}, data=order_data_json)
    return response

@allure.step('Получение списка заказов')
def list_orders_get():
    response = requests.get(data.url + data.list_orders)
    return response