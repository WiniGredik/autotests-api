import httpx  # Импортируем библиотеку HTTPX для работы с HTTP-запросами


# Учетные данные для входа в систему (данные созданного пользователя, '1' в конце логина и пароля)
# '1' добавлена в локальную часть email (user1@example.com): вариант user@example.com1 отклоняется
# валидацией EmailStr на сервере (422), поэтому '1' в конце логина = конец local-part
login_payload = {
    "email": "user1@example.com",
    "password": "string1"
}

# Шаг 1: выполняем POST-запрос к эндпоинту /api/v1/authentication/login
login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
login_response_data = login_response.json()

# Извлекаем accessToken из ответа (ответ содержит JSON с токенами)
access_token = login_response_data["token"]["accessToken"]

# Шаг 2: выполняем GET-запрос к эндпоинту /api/v1/users/me
# Токен передается в заголовке Authorization: Bearer <ACCESS_TOKEN>
headers = {"Authorization": f"Bearer {access_token}"}
user_response = httpx.get("http://localhost:8000/api/v1/users/me", headers=headers)
user_response_data = user_response.json()

# Выводим в консоль JSON-ответ от сервера с данными о пользователе и статус код ответа
print(user_response_data)
print(user_response.status_code)