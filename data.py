url = 'https://qa-scooter.education-services.ru'

create_courier = '/api/v1/courier'
login_courier = '/api/v1/courier/login'
create_order = '/api/v1/orders'
list_orders = '/api/v1/orders'
delete_courier = '/api/v1/courier/{courier_id}'

# Существующий курьер

login_exist = 'test_login'
password_exist = 'test_password'
firstName_exist = 'test'

# Несуществующий курьер

login_not_exist = "karkaratkararatak"
password_not_exist = "around_the_world"

# Данные для оформления заказа

order_data = {
    'firstName': 'Иван',
    'lastName': 'Иванов',
    'address': 'Москва, Ленина, 10',
    'metroStation': 4,
    'phone': '+79991234567',
    'rentTime': 5,
    'deliveryDate': '2026-12-30',
    'comment': 'Позвонить перед доставкой',
    'color': ['BLACK']
}
