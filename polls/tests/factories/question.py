import factory

from polls.models import Question, QuestionChoices
from polls.tests.factories.survey import SurveyFactory


class QuestionFactory(factory.django.DjangoModelFactory):
    survey = factory.SubFactory(SurveyFactory)
    text = factory.Sequence(lambda n: f"Question {n}")
    type = Question.SINGLE
    order = factory.Sequence(lambda n: n)

    class Meta:
        model = Question

class QuestionChoiceFactory(factory.django.DjangoModelFactory):
    question = factory.SubFactory(QuestionFactory)
    text = factory.Sequence(lambda n: f"Choice {n}")

    class Meta:
        model = QuestionChoices
