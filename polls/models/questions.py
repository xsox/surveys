from django.db import models

from polls.models.surveys import Survey


class Question(models.Model):
    TEXT = "text"
    SINGLE = "single"
    MULTIPLE = "multiple"

    QUESTION_TYPES = [
        (TEXT, "Text"),
        (SINGLE, "Single choice"),
        (MULTIPLE, "Multiple choice"),
    ]
    id = models.BigAutoField(primary_key=True)
    survey = models.ForeignKey(Survey, on_delete=models.CASCADE, related_name="questions")
    text = models.TextField()
    type = models.CharField(max_length=20, choices=QUESTION_TYPES, default=TEXT)
    order = models.SmallIntegerField(default=0, db_index=True)

    class Meta:
        ordering = ("order",)

    def __str__(self):
        return self.text


class QuestionChoices(models.Model):
    id = models.BigAutoField(primary_key=True)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    text = models.TextField()
    order = models.SmallIntegerField(default=0, db_index=True)

    class Meta:
        ordering = ("order",)

    def __str__(self):
        return self.text
