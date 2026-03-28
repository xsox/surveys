from django.urls import path, include

from polls.views.auth import login_author, logout_author
from polls.views.home import index
from polls.views.survey import survey_page

urlpatterns = [
    path("", index, name="index"),
    path("login_author", login_author, name="login_author"),
    path("logout_author", logout_author, name="logout_author"),
    path("survey/<int:survey_id>/", survey_page, name="survey_page"),
    path("pools/", include(("polls.api.urls", "pools_api"), namespace="pools_api")),
]