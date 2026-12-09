"""API клиент для эндпоинта /api/v1/exercises (задания курса)."""

from typing import TypedDict

from httpx import Response

from clients.api_client import APIClient


class GetExercisesQueryDict(TypedDict):
    """Описание структуры query-запроса на получение списка заданий.

    courseId передается query-параметром (?courseId=...) — GET /api/v1/exercises?courseId=...
    """

    courseId: str


class CreateExerciseRequestDict(TypedDict):
    """Описание структуры запроса на создание задания.

    Ключи в camelCase — как требует API (конвертация полей будет позже, с Pydantic).
    """

    title: str
    courseId: str
    maxScore: int
    minScore: int
    orderIndex: int
    description: str
    estimatedTime: str


class UpdateExerciseRequestDict(TypedDict):
    """Описание структуры запроса на обновление задания.

    PATCH обновляет только переданные поля; непереданное остаётся неизменным,
    поэтому каждое поле может быть значением или None (не обновлять).
    """

    title: str | None
    maxScore: int | None
    minScore: int | None
    orderIndex: int | None
    description: str | None
    estimatedTime: str | None


class ExercisesClient(APIClient):
    """Клиент для работы с /api/v1/exercises"""

    def get_exercises_api(self, query: GetExercisesQueryDict) -> Response:
        """Метод получения списка заданий для курса.

        :param query: Словарь с courseId (query-параметр строки запроса).
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get("/api/v1/exercises", params=query)

    def get_exercise_api(self, exercise_id: str) -> Response:
        """Метод получения задания по идентификатору.

        :param exercise_id: Идентификатор задания.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.get(f"/api/v1/exercises/{exercise_id}")

    def create_exercise_api(self, request: CreateExerciseRequestDict) -> Response:
        """Метод создания задания.

        :param request: Словарь с title, courseId, maxScore, minScore, orderIndex,
            description, estimatedTime.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.post("/api/v1/exercises", json=request)

    def update_exercise_api(self, exercise_id: str, request: UpdateExerciseRequestDict) -> Response:
        """Метод обновления задания по идентификатору.

        :param exercise_id: Идентификатор задания.
        :param request: Словарь с title, maxScore, minScore, orderIndex, description,
            estimatedTime (передаются только обновляемые поля).
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.patch(f"/api/v1/exercises/{exercise_id}", json=request)

    def delete_exercise_api(self, exercise_id: str) -> Response:
        """Метод удаления задания по идентификатору.

        :param exercise_id: Идентификатор задания.
        :return: Ответ от сервера в виде объекта httpx.Response
        """
        return self.delete(f"/api/v1/exercises/{exercise_id}")