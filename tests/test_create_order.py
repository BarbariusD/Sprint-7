import pytest
import allure
import data
from conftest import create_order_post

class TestCreateOrder:

    @allure.title('Создание заказа с разными вариантами цвета самоката')
    @allure.description('Проверка создания заказа с разными значениями поля color: BLACK, GREY, оба цвета и пустой список. Ожидаемый статус — 201, в ответе присутствует "track".')
    @pytest.mark.parametrize('color',[['BLACK'], ['GREY'], ['BLACK', 'GREY'], []])
    def test_create_order_with_different_colors(self, color):
        order_data = data.order_data.copy()
        order_data['color'] = color
        response = create_order_post(order_data)
        assert response.status_code == 201
        assert 'track' in response.json()


    @allure.title('Создание заказа с отсутствующим полем "color"')
    @allure.description('Проверка успешного создания заказа без передачи необязательного поля color. Ожидаемый статус — 201, в ответе присутствует "track".')
    def test_create_order_without_color_field_success(self):
        order_data = data.order_data.copy()
        order_data.pop('color')
        response = create_order_post(order_data)
        assert response.status_code == 201
        assert 'track' in response.json()