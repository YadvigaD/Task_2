import requests
import allure

from helpers.url_constants import URLConstants

class Api:
    urls = URLConstants()

    @allure.step('Создание пользователся: {name}, {email}, {password}')
    def create_user(self, name = "", email = "", password = ""):
        response = requests.post(self.urls.get_create_user_url(), data = {
            "name": name,
            "email": email,
            "password": password
        })
        return response

    @allure.step('Логин пользователся: {email}, {password}')
    def user_login(self, email = "", password = ""):
        response = requests.post(self.urls.get_user_login_url(), data={
            "email": email,
            "password": password
        })
        return response

    @allure.step('Обновление пользователся: {name}, {email}, {password}, token: {token}')
    def user_change(self, token, name = "", email = "", password = ""):
        payload = {}
        if (name != ""):
            payload["name"] = name
        if (email != ""):
            payload["email"] = email
        if (password != ""):
            payload["password"] = password
        auth_token = token if token and token.startswith("Bearer") else f"Bearer {token}" if token else ""
        response = requests.patch(self.urls.get_user_change_url(), data=payload, headers={
            'authorization': auth_token
        })
        return response

    @allure.step('Удаление пользователся с token: {token}')
    def user_delete(self, token):
        auth_token = token if token and token.startswith("Bearer") else f"Bearer {token}" if token else ""
        response = requests.delete(self.urls.get_user_change_url(), headers={
            'authorization': auth_token
        })
        return response

    @allure.step('Создание заказа: {ingridients}, token: {token}')
    def orders_create(self, token, ingridients = []):
        auth_token = token if token and token.startswith("Bearer") else f"Bearer {token}" if token else ""
        response = requests.post(self.urls.get_orders_create_url(), data={
            "ingredients": ingridients
        }, headers={
            'authorization': auth_token
        })
        return response

    @allure.step('Заказы пользователя с token: {token}')
    def user_orders(self, token):
        auth_token = token if token and token.startswith("Bearer") else f"Bearer {token}" if token else ""
        response = requests.get(self.urls.get_order_user_url(),  headers={
            'authorization': auth_token
        })
        return response

    @allure.step('Полуение списка ингридиентов')
    def ingridients(self):
        response = requests.get(self.urls.get_ingridients_url())
        return response
