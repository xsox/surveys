from django.contrib import admin

from polls.models import AnswerChoice, Answer, Survey, SurveyParticipation, Question, QuestionChoices


@admin.register(Survey)
class SurveyAdmin(admin.ModelAdmin):
    pass


@admin.register(SurveyParticipation)
class SurveyParticipationAdmin(admin.ModelAdmin):
    model = AnswerChoice


class QuestionChoicesInline(admin.TabularInline):
    model = QuestionChoices
    extra = 3


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    inlines = [QuestionChoicesInline]


class AnswerChoiceInline(admin.TabularInline):
    model = AnswerChoice
    extra = 3


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    inlines = [AnswerChoiceInline]
