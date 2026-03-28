from django.db import models

from polls.models.questions import Question, QuestionChoices
from polls.models.surveys import SurveyParticipation


class Answer(models.Model):
    id = models.BigAutoField(primary_key=True)
    participation = models.ForeignKey(
        SurveyParticipation,
        on_delete=models.CASCADE,
        related_name="answers",
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="questions",
    )
    text = models.TextField(blank=True, null=True)

    class Meta:
        indexes = [
            models.Index(fields=["participation", "question"]),
        ]

    def __str__(self):
        return f"{self.question.text} - {self.participation.user_uuid}"

class AnswerChoice(models.Model):
    id = models.BigAutoField(primary_key=True)
    answer = models.ForeignKey(Answer, on_delete=models.CASCADE)
    choice = models.ForeignKey(QuestionChoices, on_delete=models.CASCADE)

    class Meta:
        unique_together = ("answer", "choice")
        indexes = [
            models.Index(fields=["answer", "choice"]),
        ]

    def __str__(self):
        return f"{self.answer.id} - {self.choice.text}"
