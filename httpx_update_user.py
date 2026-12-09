import httpx  # Импортируем библиотеку HTTPX для работы с HTTP-запросами

from tools.fakers import get_random_email  # Импортируем функцию для генерации случайного email

BASE_URL = "http://localhost:8000/api/v1"

# Создаем пользователя
create_user_payload = {
    "email": get_random_email(),
    "password": "string",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string"
}
create_user_response = httpx.post(f"{BASE_URL}/users", json=create_user_payload)
create_user_response_data = create_user_response.json()
print('Create user data:', create_user_response_data)

# Проходим аутентификацию с данными только что созданного пользователя
login_payload = {
    "email": create_user_payload['email'],
    "password": create_user_payload['password']
}
login_response = httpx.post(f"{BASE_URL}/authentication/login", json=login_payload)
login_response_data = login_response.json()
print('Login data:', login_response_data)

# Обновляем ранее созданного пользователя (PATCH /api/v1/users/{user_id})
# email передается случайным значением, чтобы избежать конфликтов и ошибок
update_user_payload = {
    "email": get_random_email(),
    "lastName": "string",
    "firstName": "string",
    "middleName": "string"
}
update_user_headers = {
    "Authorization": f"Bearer {login_response_data['token']['accessToken']}"
}
update_user_response = httpx.patch(
    f"{BASE_URL}/users/{create_user_response_data['user']['id']}",
    json=update_user_payload,
    headers=update_user_headers
)
update_user_response_data = update_user_response.json()
print('Update user data:', update_user_response_data)