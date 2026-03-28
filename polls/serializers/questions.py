from typing import Any

from rest_framework import serializers

from polls.models import Question


class QuestionListSerializer(serializers.ListSerializer):
    def update(self, instances, validated_data):
        instance_mapping = {q.id: q for q in instances}
        data_mapping = {
            item.get("id"): item for item in validated_data if item.get("id")
        }
        result = []
        serializers.ValidationError()
        # update question
        for question_id, data in data_mapping.items():
            instance = instance_mapping.get(question_id, None)
            if instance:
                result.append(self.child.update(instance, data))
        # create
        for data in validated_data:
            if not data.get("id"):
                result.append(self.child.create(data))

        # delete
        for question_id, instance in instance_mapping.items():
            if question_id not in data_mapping:
                instance.delete()
        return result


class QuestionCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ("id", "text", "type", "order")
        list_serializer_class = QuestionListSerializer


class QuestionSerializer(serializers.ModelSerializer):
    choices = serializers.SerializerMethodField()
    class Meta:
        model = Question
        fields = ("id", "text", "type", "choices")

    def get_choices(self, obj: Question) -> list[Any]:
        if obj.type in [Question.SINGLE, Question.MULTIPLE]:
            return [
                {
                    "id": qc.id,
                    "text": qc.text
                } for qc in obj.questionchoices_set.all()
            ]
        return []
