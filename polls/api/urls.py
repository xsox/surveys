from django.urls import path, include
from rest_framework.routers import DefaultRouter

from polls.api.views.questions import QuestionsViewSet
from polls.api.views.surveys import SurveyViewSet

app_name = "polls"

router = DefaultRouter()
router.register(r"survey", SurveyViewSet, basename="survey")
router.register(r"question", QuestionsViewSet, basename="question")
urlpatterns = [
    path("api/", include(router.urls)),
]
