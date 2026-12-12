from clients.users.users_schema import CreateUserResponseSchema, GetUserResponseSchema, UserSchema
from tools.assertions.base import assert_equal


def assert_user(actual: UserSchema, expected: UserSchema) -> None:
    """
    Проверяет корректность данных пользователя.

    :param actual: Фактические данные пользователя из ответа API.
    :param expected: Ожидаемые данные пользователя (ответ при создании).
    :raises AssertionError: Если какое-либо из значений не совпадает.
    """
    assert_equal(actual.id, expected.id, "id")
    assert_equal(actual.email, expected.email, "email")
    assert_equal(actual.last_name, expected.last_name, "last_name")
    assert_equal(actual.first_name, expected.first_name, "first_name")
    assert_equal(actual.middle_name, expected.middle_name, "middle_name")


def assert_get_user_response(get_user_response: GetUserResponseSchema, create_user_response: CreateUserResponseSchema) -> None:
    """
    Проверяет, что данные пользователя при запросе совпадают с данными при создании.

    :param get_user_response: Ответ API при запросе пользователя.
    :param create_user_response: Ответ API при создании пользователя.
    :raises AssertionError: Если данные пользователя не совпадают.
    """
    assert_user(get_user_response.user, create_user_response.user)