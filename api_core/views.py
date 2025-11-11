from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Definition, FunFact, Blague, Example, Story
from .serializers import DefinitionSerializer, FunFactSerializer, BlagueSerializer, ExampleSerializer, StorySerializer
from .models import QuizQuestion, QuizAnswer
from .serializers import QuizQuestionSerializer, QuizAnswerSerializer
from rest_framework import status


# API qui gère les définitions
class DefinitionViewSet(viewsets.ModelViewSet):
    queryset = Definition.objects.all()
    serializer_class = DefinitionSerializer

# API qui renvoie des funfacts
class FunFactViewSet(viewsets.ModelViewSet):
    queryset = FunFact.objects.all()
    serializer_class = FunFactSerializer

# API qui renvoie des blagues
class BlagueViewSet(viewsets.ModelViewSet):
    queryset = Blague.objects.all()
    serializer_class = BlagueSerializer

# API pour les exemples pédagogiques (GET/POST/PUT/DELETE)
class ExampleViewSet(viewsets.ModelViewSet):
    queryset = Example.objects.all()
    serializer_class = ExampleSerializer

# API pour créer une histoire collaborative
class StoryViewSet(viewsets.ModelViewSet):
    queryset = Story.objects.all()
    serializer_class = StorySerializer

    # Endpoint custom pour récupérer l’histoire complète
    @action(detail=False, methods=['get'])
    def full_story(self, request):
        sentences = Story.objects.values_list('sentence', flat=True)
        return Response({"story": " ".join(sentences)})

# API “cascade” pour montrer les APIs qui s’appellent entre elles
class CascadeViewSet(viewsets.ViewSet):
    def list(self, request):
        # Appelle interne à d’autres endpoints
        definition = Definition.objects.first()
        funfact = FunFact.objects.first()
        blague = Blague.objects.first()
        response = {
            "definition": definition.text if definition else "Pas de définition 😅",
            "funfact": funfact.text if funfact else "Pas de funfact 😅",
            "blague": blague.text if blague else "Pas de blague 😅"
        }
        return Response(response)
class QuizQuestionViewSet(viewsets.ModelViewSet):
    queryset = QuizQuestion.objects.all()
    serializer_class = QuizQuestionSerializer

class QuizAnswerViewSet(viewsets.ModelViewSet):
    queryset = QuizAnswer.objects.all()
    serializer_class = QuizAnswerSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"message": f"La réponse '{instance.answer_text}' a été supprimée avec succès "},
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)  # partial=True pour PATCH
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response({
            "message": f"La réponse a été modifiée avec succès ",
            "updated_answer": serializer.data
        })

