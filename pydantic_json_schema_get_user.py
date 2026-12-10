"""Скрипт практики работы с JSON schema: create user -> get_user_api -> валидация схемы ответа GetUserResponseSchema.model_json_schema() через validate_json_schema."""

from clients.private_http_builder import AuthenticationUserSchema
from clients.users.private_users_client import get_private_users_client
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import CreateUserRequestSchema, GetUserResponseSchema
from tools.assertions.schema import validate_json_schema
from tools.fakers import get_random_email

public_users_client = get_public_users_client()

create_user_request = CreateUserRequestSchema(
    email=get_random_email(),
    password="string",
    last_name="string",
    first_name="string",
    middle_name="string"
)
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

# Генерируем JSON-схему из Pydantic-модели ответа и валидируем JSON ответа API
get_user_response_schema = GetUserResponseSchema.model_json_schema()

# Валидация JSON-схемы ответа эндпоинта GET /api/v1/users/{user_id}
validate_json_schema(instance=get_user_response.json(), schema=get_user_response_schema)
print('JSON schema validation OK: GET /api/v1/users/{user_id} соответствует GetUserResponseSchema')