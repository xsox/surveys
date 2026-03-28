import factory

from polls.models import Answer
from polls.tests.factories.question import QuestionFactory
from polls.tests.factories.survey import SurveyParticipationFactory


class AnswerFactory(factory.django.DjangoModelFactory):
    participation = factory.SubFactory(SurveyParticipationFactory)
    question = factory.SubFactory(QuestionFactory)

    class Meta:
        model = Answer
