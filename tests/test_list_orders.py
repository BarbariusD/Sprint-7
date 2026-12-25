import requests
import allure
import data


class TestListOrders:

    @allure.title('Получение списка заказа')
    @allure.description('Проверка получения списка заказов. Ожидаемый статус ответа — 200, в теле ответа присутствует поле "orders" со списком заказов.')
    def test_list_orders(self):
        response = requests.get(data.url + data.list_orders)
        assert response.status_code == 200
        assert 'orders' in response.json()