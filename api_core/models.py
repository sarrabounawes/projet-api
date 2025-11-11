# api_core/models.py
from django.db import models

class Definition(models.Model):
    text = models.TextField()

class FunFact(models.Model):
    text = models.TextField()

class Blague(models.Model):
    theme = models.CharField(max_length=50)
    text = models.TextField()

class Example(models.Model):
    method = models.CharField(max_length=10)  # GET, POST, PUT, DELETE
    description = models.TextField()

class Story(models.Model):
    sentence = models.TextField()
# Quiz conversation API
class QuizQuestion(models.Model):
    question = models.TextField()

    def __str__(self):
        return self.question

class QuizAnswer(models.Model):
    question = models.ForeignKey(QuizQuestion, on_delete=models.CASCADE, related_name="answers")
    answer_text = models.TextField()
    is_official = models.BooleanField(default=False)  # optionnel : marquer la bonne réponse

    def __str__(self):
        return f"{self.answer_text} (Q: {self.question.id})"

# Create your models here.
