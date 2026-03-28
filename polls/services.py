import uuid

from django.utils import timezone
from rest_framework.generics import get_object_or_404

from polls.models import SurveyParticipation, Question, Answer, Survey


def get_next_question_choices(survey_id: int, user_uuid: str):
    survey = get_object_or_404(Survey, id=survey_id)
    try:
        user_uuid = uuid.UUID(user_uuid)
    except ValueError:
        raise ValueError("invalid user_uuid")
    participation, _ = SurveyParticipation.objects.get_or_create(survey=survey, user_uuid=user_uuid)
    if participation.completed:
        return None, participation
    answered_ids = Answer.objects.filter(participation=participation).values_list("question_id", flat=True)
    next_question = Question.objects.filter(survey_id=survey_id).exclude(id__in=answered_ids).order_by("order").first()
    if not next_question:
        participation.completed = True
        participation.end_time = timezone.now()
        participation.save()
        return None, participation
    return next_question, participation
