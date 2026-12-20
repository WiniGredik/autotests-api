import allure
from clients.errors_schema import InternalErrorResponseSchema
from clients.exercises.exercises_schema import (
    CreateExerciseRequestSchema,
    CreateExerciseResponseSchema,
    ExerciseSchema,
    GetExerciseResponseSchema,
    UpdateExerciseRequestSchema,
    UpdateExerciseResponseSchema,
)
from tools.assertions.base import assert_equal, assert_length
from tools.assertions.errors import assert_internal_error_response
from tools.logger import get_logger  # Импортируем функцию для создания логгера

logger = get_logger("EXERCISES_ASSERTIONS")  # Создаем логгер с именем "EXERCISES_ASSERTIONS"


@allure.step("Check create exercise response")
def assert_create_exercise_response(request: CreateExerciseRequestSchema, response: CreateExerciseResponseSchema):
    """
    Проверяет, что ответ на создание задания соответствует данным запроса.

    :param request: Данные запроса на создание задания.
    :param response: Данные ответа на создание задания.
    :raises AssertionError: Если поля ответа не соответствуют полям запроса.
    """
    # Логируем факт начала проверки
    logger.info("Check create exercise response")

    # Остальной код без изменений
    assert_equal(response.exercise.title, request.title, "title")
    assert_equal(response.exercise.course_id, request.course_id, "course_id")
    assert_equal(response.exercise.max_score, request.max_score, "max_score")
    assert_equal(response.exercise.min_score, request.min_score, "min_score")
    assert_equal(response.exercise.order_index, request.order_index, "order_index")
    assert_equal(response.exercise.description, request.description, "description")
    assert_equal(response.exercise.estimated_time, request.estimated_time, "estimated_time")


@allure.step("Check exercise")
def assert_exercise(actual: ExerciseSchema, expected: ExerciseSchema):
    """
    Проверяет, что модель задания соответствует ожидаемой.

    :param actual: Фактическая модель задания.
    :param expected: Ожидаемая модель задания.
    :raises AssertionError: Если поля модели задания не совпадают.
    """
    # Логируем факт начала проверки
    logger.info("Check exercise")

    # Остальной код без изменений
    assert_equal(actual.id, expected.id, "id")
    assert_equal(actual.title, expected.title, "title")
    assert_equal(actual.course_id, expected.course_id, "course_id")
    assert_equal(actual.max_score, expected.max_score, "max_score")
    assert_equal(actual.min_score, expected.min_score, "min_score")
    assert_equal(actual.order_index, expected.order_index, "order_index")
    assert_equal(actual.description, expected.description, "description")
    assert_equal(actual.estimated_time, expected.estimated_time, "estimated_time")


@allure.step("Check get exercise response")
def assert_get_exercise_response(actual: GetExerciseResponseSchema, expected: CreateExerciseResponseSchema):
    """
    Проверяет, что ответ на получение задания соответствует ожидаемому ответу на его создание.

    :param actual: Фактический ответ получения задания.
    :param expected: Ожидаемый ответ создания задания.
    :raises AssertionError: Если ответы не соответствуют.
    """
    # Логируем факт начала проверки
    logger.info("Check get exercise response")

    # Остальной код без изменений
    assert_exercise(actual.exercise, expected.exercise)


@allure.step("Check update exercise response")
def assert_update_exercise_response(request: UpdateExerciseRequestSchema, response: UpdateExerciseResponseSchema):
    """
    Проверяет, что ответ на обновление задания соответствует данным запроса.

    :param request: Данные запроса на обновление задания.
    :param response: Данные ответа на обновление задания.
    :raises AssertionError: Если поля ответа не соответствуют полям запроса.
    """
    # Логируем факт начала проверки
    logger.info("Check update exercise response")

    # Остальной код без изменений
    assert_equal(response.exercise.title, request.title, "title")
    assert_equal(response.exercise.max_score, request.max_score, "max_score")
    assert_equal(response.exercise.min_score, request.min_score, "min_score")
    assert_equal(response.exercise.order_index, request.order_index, "order_index")
    assert_equal(response.exercise.description, request.description, "description")
    assert_equal(response.exercise.estimated_time, request.estimated_time, "estimated_time")


@allure.step("Check exercise not found response")
def assert_exercise_not_found_response(actual: InternalErrorResponseSchema):
    """
    Проверяет, что ответ на запрос получения удалённого задания соответствует внутренней ошибке "Exercise not found".

    :param actual: Фактический ответ внутренней ошибки.
    :raises AssertionError: Если ответ не соответствует ошибке "Exercise not found".
    """
    # Логируем факт начала проверки
    logger.info("Check exercise not found response")

    # Остальной код без изменений
    expected = InternalErrorResponseSchema(details="Exercise not found")
    assert_internal_error_response(actual, expected)


@allure.step("Check get exercises response")
def assert_get_exercises_response(actual: GetExercisesResponseSchema, expected: list[ExerciseSchema]):
    """
    Проверяет, что ответ на получение списка заданий содержит ожидаемые задания.

    :param actual: Фактический ответ списка заданий.
    :param expected: Список ожидаемых заданий.
    :raises AssertionError: Если список заданий или поля заданий не совпадают.
    """
    # Логируем факт начала проверки
    logger.info("Check get exercises response")

    # Остальной код без изменений
    assert_length(actual.exercises, expected, "exercises")

    for index, exercise in enumerate(expected):
        assert_exercise(actual.exercises[index], exercise)