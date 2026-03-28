from django.http import HttpRequest
from django.shortcuts import render

from polls.models import Survey


def index(request: HttpRequest):
    if request.user.is_authenticated and request.user.is_staff:
        surveys = Survey.objects.filter(author=request.user)
        template = "index/author.html"
    else:
        surveys = Survey.objects.all()
        template = "index/respondent.html"

    return render(request, template, {"surveys": surveys})
