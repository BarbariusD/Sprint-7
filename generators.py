from faker import Faker
from random import randint
import allure

fake = Faker()

@allure.step ('Генерация данных для создания курьера')
def generate_courier_data():
    courier_data = {'login': f'test_test_courier_{randint(1000,9999)}',
                    'password': fake.password(), 
                    'firstName': fake.first_name()}
    return courier_data
