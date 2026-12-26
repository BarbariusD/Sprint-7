import requests
import allure
import data
from conftest import list_orders_get

class TestListOrders:

    @allure.title('Получение списка заказа')
    @allure.description('Проверка получения списка заказов. Ожидаемый статус ответа — 200, в теле ответа присутствует поле "orders" со списком заказов.')
    def test_list_orders(self):
        response = list_orders_get()
        assert response.status_code == 200
        assert 'orders' in response.json()