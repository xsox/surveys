from rest_framework import viewsets

from polls.models import Survey
from polls.permissions import IsAdminOrReadOnly
from polls.serializers.surveys import SurveySerializer


class SurveyViewSet(viewsets.ModelViewSet):
    queryset = Survey.objects.all()
    permission_classes = (IsAdminOrReadOnly,)
    serializer_class = SurveySerializer
