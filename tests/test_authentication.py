from http import HTTPStatus

import pytest  # Импортируем библиотеку pytest

from clients.authentication.authentication_client import get_authentication_client
from clients.authentication.authentication_schema import LoginRequestSchema, LoginResponseSchema
from clients.users.public_users_client import get_public_users_client
from clients.users.users_schema import CreateUserRequestSchema
from tools.assertions.authentication import assert_login_response
from tools.assertions.base import assert_status_code
from tools.assertions.schema import validate_json_schema

import allure
from allure_commons.types import Severity
from tools.allure.epics import AllureEpic
from tools.allure.features import AllureFeature
from tools.allure.stories import AllureStory
from tools.allure.tags import AllureTag


@pytest.mark.regression  # Добавили маркировку regression
@pytest.mark.authentication  # Добавили маркировку authentication
@allure.tag(AllureTag.REGRESSION, AllureTag.AUTHENTICATION)
@allure.epic(AllureEpic.LMS)
@allure.feature(AllureFeature.AUTHENTICATION)
@allure.parent_suite(AllureEpic.LMS)
@allure.suite(AllureFeature.AUTHENTICATION)
@allure.story(AllureStory.LOGIN)
@allure.title("Login with correct email and password")
@allure.severity(Severity.BLOCKER)
def test_login():
    # Инициализируем клиентов: для создания пользователя и для аутентификации
    public_users_client = get_public_users_client()
    authentication_client = get_authentication_client()

    # Создаем нового пользователя (проверять создание не нужно — для этого есть отдельный тест)
    request = CreateUserRequestSchema()
    public_users_client.create_user(request)

    # Выполняем аутентификацию
    login_request = LoginRequestSchema(email=request.email, password=request.password)
    login_response = authentication_client.login_api(login_request)

    # Десериализуем JSON-ответ в LoginResponseSchema (преобразуем JSON-ответ в объект модели)
    login_response_data = LoginResponseSchema.model_validate_json(login_response.text)

    # Проверяем статус-код ответа (200)
    assert_status_code(login_response.status_code, HTTPStatus.OK)

    # Проверяем корректность тела ответа
    assert_login_response(login_response_data)

    # Проверяем, что ответ соответствует JSON-схеме LoginResponseSchema
    validate_json_schema(login_response.json(), login_response_data.model_json_schema())