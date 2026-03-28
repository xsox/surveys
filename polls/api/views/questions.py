from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from polls.serializers.questions import QuestionSerializer
from polls.services import get_next_question_choices


class QuestionsViewSet(viewsets.ViewSet):

    @action(
        detail=True,
        methods=["get"],
    )
    def next_question(self, request: Request, pk: int):
        user_uuid = request.query_params.get("user_uuid")
        if not user_uuid:
            return Response({"detail": "user_uuid is required"}, status=status.HTTP_400_BAD_REQUEST)
        try:
            question_data, participation = get_next_question_choices(pk, user_uuid)
        except ValueError:
            return Response({"detail": "Invalid user_uuid"}, status=status.HTTP_400_BAD_REQUEST)
        if not question_data:
            return Response({"message": "Survey completed"}, status=status.HTTP_200_OK)
        serializer = QuestionSerializer(instance=question_data)
        return Response(serializer.data, status=status.HTTP_200_OK)
