from django.http import HttpRequest
from django.shortcuts import render, get_object_or_404

from polls.models import Survey


def survey_page(request: HttpRequest, survey_id: int):
    survey = get_object_or_404(Survey, id=survey_id)
    return render(request, "surveys.html", {"survey_id": survey.id})
