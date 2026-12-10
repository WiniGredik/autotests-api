"""Скрипт: создание пользователя -> get_user_api -> валидация JSON-схемы ответа GetUserResponseSchema.model_json_schema() через validate_json_schema (faker: данные генерируются на уровне моделей)."""

from clients.private_http_builder import AuthenticationUserSchema
from clients.users.private_users_client import get_private_users_client
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import CreateUserRequestSchema, GetUserResponseSchema
from tools.assertions.schema import validate_json_schema

public_users_client = get_public_users_client()

# Данные генерируются на уровне модели — без аргументов
create_user_request = CreateUserRequestSchema()
create_user_response = public_users_client.create_user(create_user_request)
print('Create user data:', create_user_response)

authentication_user = AuthenticationUserSchema(
    email=create_user_request.email,
    password=create_user_request.password
)
private_users_client = get_private_users_client(authentication_user)

# Запрос на получение данных созданного пользователя (низкоуровневый метод API-клиента)
get_user_response = private_users_client.get_user_api(create_user_response.user.id)
print('Get user data:', get_user_response.json())

# JSON-схема из Pydantic-модели ответа + валидация ответа API по схеме
get_user_response_schema = GetUserResponseSchema.model_json_schema()
validate_json_schema(instance=get_user_response.json(), schema=get_user_response_schema)
print('JSON schema validation OK: GET /api/v1/users/{user_id} соответствует GetUserResponseSchema')