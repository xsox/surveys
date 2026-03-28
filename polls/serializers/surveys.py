from typing import Any

from django.db import transaction
from rest_framework import serializers
from polls.models import Survey
from polls.serializers.questions import QuestionCreateSerializer


class SurveySerializer(serializers.ModelSerializer):
    author = serializers.HiddenField(default=serializers.CurrentUserDefault())
    questions = QuestionCreateSerializer(many=True, required=False)

    class Meta:
        model = Survey
        fields = ("title", "author", "questions")

    @transaction.atomic
    def create(self, validated_data: dict[str, Any]) -> Survey:
        questions_data = validated_data.pop("questions", [])
        survey = super().create(validated_data)
        question_serializer = QuestionCreateSerializer(
            data=questions_data,
            many=True
        )
        question_serializer.is_valid(raise_exception=True)
        question_serializer.save(survey=survey)
        return survey

    @transaction.atomic
    def update(self, instance: Survey, validated_data: dict[str, Any]) -> Survey:
        questions_data = validated_data.pop("questions", None)
        survey = super().update(instance, validated_data)
        if questions_data is not None:
            serializer = QuestionCreateSerializer(
                instance=survey.questions.all(),
                data=questions_data,
                many=True
            )
            serializer.is_valid(raise_exception=True)
            serializer.save(survey=survey)
        return survey
