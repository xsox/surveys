import uuid

from django.contrib.auth.models import User
from django.db import models


class Survey(models.Model):
    id = models.BigAutoField(primary_key=True)
    title = models.CharField(max_length=255)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="created_survey")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class SurveyParticipation(models.Model):
    id = models.BigAutoField(primary_key=True)
    survey = models.ForeignKey(Survey, on_delete=models.CASCADE, related_name="participated_survey")
    user_uuid = models.UUIDField(default=uuid.uuid4, editable=False, db_index=True)
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    completed = models.BooleanField(default=False)

    class Meta:
        indexes = [
            models.Index(fields=["survey", "user_uuid"]),
            ]

    def __str__(self):
        return f"{self.user_uuid} - {self.survey.title}"
