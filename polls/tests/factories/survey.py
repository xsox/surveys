import uuid

import factory
from django.utils import timezone

from polls.models import Survey, SurveyParticipation
from polls.tests.factories.user import UserFactory


class SurveyFactory(factory.django.DjangoModelFactory):
    author = factory.SubFactory(UserFactory)

    class Meta:
        model = Survey


class SurveyParticipationFactory(factory.django.DjangoModelFactory):
    survey = factory.SubFactory(SurveyFactory)
    user_uuid = factory.LazyFunction(uuid.uuid4)
    completed = False
    start_time = factory.LazyFunction(timezone.now)

    class Meta:
        model = SurveyParticipation
