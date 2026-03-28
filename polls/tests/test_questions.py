import uuid
from http import HTTPStatus

import pytest
from django.urls import reverse
from rest_framework.test import APIClient

from polls.models import Survey
from polls.tests.factories.answer import AnswerFactory
from polls.tests.factories.question import QuestionFactory, QuestionChoiceFactory
from polls.tests.factories.survey import SurveyFactory, SurveyParticipationFactory


@pytest.mark.django_db
class TestQuestionsViewSet:

    def test_missing_user_uuid(self, survey: Survey, url, client: APIClient):
        response = client.get(url)
        assert response.status_code == HTTPStatus.BAD_REQUEST
        assert response.json()["detail"] == "user_uuid is required"

    def test_invalid_user_uuid(self, client, url):
        response = client.get(url, {"user_uuid": "invalid"})
        assert response.status_code == HTTPStatus.BAD_REQUEST
        assert response.json()["detail"] == "Invalid user_uuid"

    def test_returns_next_question(self, client, survey, url):
        q1 = QuestionFactory(survey=survey, order=1)
        q2 = QuestionFactory(survey=survey, order=2)

        QuestionChoiceFactory.create_batch(2, question=q1)
        QuestionChoiceFactory.create_batch(2, question=q2)

        user_uuid = str(uuid.uuid4())

        response = client.get(url, {"user_uuid": user_uuid})
        assert response.status_code == HTTPStatus.OK
        data = response.json()
        assert data["id"] == q1.pk
        assert len(data["choices"]) == 2

    def test_skips_answered_questions(self, client, survey, url):
        q1 = QuestionFactory(survey=survey, order=1)
        q2 = QuestionFactory(survey=survey, order=2)

        participation = SurveyParticipationFactory(survey=survey)
        AnswerFactory(participation=participation, question=q1)

        response = client.get(url, {"user_uuid": str(participation.user_uuid)})
        assert response.status_code == HTTPStatus.OK
        assert response.json()["id"] == q2.pk

    def test_survey_completed(self, client, survey, url):
        participation = SurveyParticipationFactory(
            survey=survey,
            completed=True
        )

        response = client.get(url, {"user_uuid": str(participation.user_uuid)}
        )

        assert response.status_code == HTTPStatus.OK
        assert response.json()["message"] == "Survey completed"

    @pytest.fixture
    def client(self):
        return APIClient()

    @pytest.fixture
    def survey(self):
        return SurveyFactory()

    @pytest.fixture
    def url(self, survey: Survey):
        return reverse("pools_api:question-next-question", kwargs={"pk": survey.id})
