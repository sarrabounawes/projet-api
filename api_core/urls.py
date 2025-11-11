from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DefinitionViewSet, FunFactViewSet, BlagueViewSet, ExampleViewSet, StoryViewSet, CascadeViewSet
from .views import QuizQuestionViewSet, QuizAnswerViewSet

router = DefaultRouter()
router.register(r'definitions', DefinitionViewSet)
router.register(r'funfacts', FunFactViewSet)
router.register(r'blagues', BlagueViewSet)
router.register(r'examples', ExampleViewSet)
router.register(r'stories', StoryViewSet, basename='story')
router.register(r'cascade', CascadeViewSet, basename='cascade')


router.register(r'quiz-questions', QuizQuestionViewSet)
router.register(r'quiz-answers', QuizAnswerViewSet)


urlpatterns = [
    path('', include(router.urls)),
]
