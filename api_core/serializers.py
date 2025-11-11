# api_core/serializers.py
from rest_framework import serializers
from .models import Definition, FunFact, Blague, Example, Story
from .models import QuizQuestion, QuizAnswer

class DefinitionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Definition
        fields = '__all__'

class FunFactSerializer(serializers.ModelSerializer):
    class Meta:
        model = FunFact
        fields = '__all__'

class BlagueSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blague
        fields = '__all__'

class ExampleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Example
        fields = '__all__'

class StorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Story
        fields = '__all__'


class QuizAnswerSerializer(serializers.ModelSerializer):
    class Meta:
        model = QuizAnswer
        fields = ["id", "question", "answer_text", "is_official"]

class QuizQuestionSerializer(serializers.ModelSerializer):
    answers = QuizAnswerSerializer(many=True, read_only=True)  # inclure les réponses si besoin

    class Meta:
        model = QuizQuestion
        fields = ["id", "question", "answers"]
