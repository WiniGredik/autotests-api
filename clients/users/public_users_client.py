"""Публичный API клиент для эндпоинта /api/v1/users (методы без авторизации)."""

from typing import TypedDict

from httpx import Response

from clients.api_client import APIClient


class CreateUserRequestDict(TypedDict):
    """Структура запроса на создание пользователя.

    Ключи в camelCase — как требует API (конвертация полей будет позже,
    при знакомстве с Pydantic).
    """

    email: str
    password: str
    lastName: str
    firstName: str
    middleName: str


class PublicUsersClient(APIClient):
    """Клиент публичных методов /api/v1/users, не требующих авторизации.

    Наследует get/post/patch/delete от APIClient (extend — добавляет
    предметный метод create_user_api поверх базового клиента).
    """

    def create_user_api(self, request: CreateUserRequestDict) -> Response:
        """Создаёт пользователя через POST-запрос к /api/v1/users.

        :param request: Словарь с данными пользователя (email, password,
            lastName, firstName, middleName); email должен быть случайным
            значением (например, через tools.fakers.get_random_email),
            чтобы избежать конфликтов «User with email ... already exists».
        :return: Ответ от сервера в виде объекта httpx.Response
            (при успехе — {"user": {id, email, lastName, firstName, middleName}}).
        """
        return self.post("/api/v1/users", json=request)