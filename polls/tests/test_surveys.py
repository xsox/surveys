import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from polls.tests.factories.survey import SurveyFactory
from polls.tests.factories.question import QuestionFactory
from polls.tests.factories.user import UserFactory


@pytest.mark.django_db
class TestSurveyViewSet:

    @pytest.fixture
    def client(self):
        return APIClient()

    @pytest.fixture
    def survey_data(self):
        return {
            "title": "New Survey",
            "questions": [
                {"text": "question 1", "type": "single", "order": 1},
                {"text": "question 2", "type": "multiple", "order": 2},
            ],
        }


    @pytest.fixture
    def user_admin(self):
        return UserFactory(is_staff=True)

    def test_create_survey_with_questions(self, client, survey_data, user_admin):
        client.force_authenticate(user_admin)
        url = reverse("polls:survey-list")
        response = client.post(url, survey_data, format="json")

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == survey_data["title"]
        assert len(data["questions"]) == 2
        assert data["questions"][0]["text"] == "question 1"

    def test_update_survey_questions(self, client, survey_data, user_admin):
        client.force_authenticate(user_admin)

        survey = SurveyFactory(author=user_admin)
        q1 = QuestionFactory(survey=survey, text="Old question 1", order=1)
        QuestionFactory(survey=survey, text="Old question 2", order=2)

        url = reverse("pools_api:survey-detail", kwargs={"pk": survey.pk})

        updated_data = {
            "title": "Updated Survey",
            "questions": [
                {"id": q1.pk, "text": "Updated question 1", "type": "single", "order": 1},
                {"text": "New question 3", "type": "text", "order": 3},
            ],
        }

        response = client.put(url, updated_data, format="json")
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Survey"
        assert len(data["questions"]) == 2
        texts = [q["text"] for q in data["questions"]]
        assert "Updated question 1" in texts
        assert "New question 3" in texts
        assert "Old question 2" not in texts
