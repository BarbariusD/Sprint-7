import pytest
import requests
import json
import allure
import data


class TestCreateOrder:

    @allure.title('Создание заказа с разными вариантами цвета самоката')
    @allure.description('Проверка создания заказа с разными значениями поля color: BLACK, GREY, оба цвета и пустой список. Ожидаемый статус — 201, в ответе присутствует "track".')
    @pytest.mark.parametrize('color',[['BLACK'], ['GREY'], ['BLACK', 'GREY'], []])
    def test_create_order_with_different_colors(self, color):
        order_data = data.order_data.copy()
        order_data['color'] = color
        order_data_json = json.dumps(order_data)
        response = requests.post(data.url + data.create_order, headers={'Content-Type': 'application/json'}, data=order_data_json)
        assert response.status_code == 201
        assert 'track' in response.json()


    @allure.title('Создание заказа с отсутствующим полем "color"')
    @allure.description('Проверка успешного создания заказа без передачи необязательного поля color. Ожидаемый статус — 201, в ответе присутствует "track".')
    def test_create_order_without_color_field_success(self):
        order_data = data.order_data.copy()
        order_data.pop('color')
        order_data_json = json.dumps(order_data)
        response = requests.post(data.url + data.create_order, headers={'Content-Type': 'application/json'}, data=order_data_json)
        assert response.status_code == 201
        assert 'track' in response.json()