from http import HTTPStatus

import pytest

from clients.errors_schema import ValidationErrorResponseSchema
from clients.files.files_client import FilesClient
from tools.assertions.base import assert_status_code
from tools.assertions.files import assert_get_file_with_incorrect_file_id_response
from tools.assertions.schema import validate_json_schema

import allure
from allure_commons.types import Severity
from tools.allure.epics import AllureEpic
from tools.allure.features import AllureFeature
from tools.allure.stories import AllureStory
from tools.allure.tags import AllureTag


@pytest.mark.files
@pytest.mark.regression
@allure.tag(AllureTag.FILES, AllureTag.REGRESSION)
@allure.epic(AllureEpic.LMS)
@allure.feature(AllureFeature.FILES)
@allure.parent_suite(AllureEpic.LMS)
@allure.suite(AllureFeature.FILES)
class TestFiles:
    @allure.tag(AllureTag.GET_ENTITY)
    @allure.story(AllureStory.GET_ENTITY)
    @allure.title("Get file with incorrect file id")
    @allure.severity(Severity.BLOCKER)
    @allure.sub_suite(AllureStory.GET_ENTITY)
    def test_get_file_with_incorrect_file_id(self, files_client: FilesClient):
        # 1. Отправляем запрос на получение файла с заведомо некорректным file_id
        # API ожидает валидный UUID — это приведёт к ошибке валидации
        response = files_client.get_file_api("incorrect-file-id")

        # 2. Десериализуем JSON-ответ в модель ошибки валидации
        response_data = ValidationErrorResponseSchema.model_validate_json(response.text)

        # 3. Проверяем, что API возвращает статус-код 422 (Unprocessable Entity)
        assert_status_code(response.status_code, HTTPStatus.UNPROCESSABLE_ENTITY)

        # 4. Проверяем тело ответа функцией assert_get_file_with_incorrect_file_id_response
        assert_get_file_with_incorrect_file_id_response(response_data)

        # 5. Добавляем проверку JSON-схемы ответа с валидационной ошибкой
        validate_json_schema(response.json(), response_data.model_json_schema())