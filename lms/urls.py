from django.urls import path
from .views import (
    ClassListCreateView, ClassDetailView,
    LessonListCreateView, LessonDetailView,
    LessonProblemListCreateView, LessonProblemSubmitView,
    ClassEnrollView,
)


urlpatterns = [
    path('classes/', ClassListCreateView.as_view(), name='class-list-create'),
    path('classes/<int:pk>/', ClassDetailView.as_view(), name='class-detail'),
    path('classes/<int:class_id>/enroll/', ClassEnrollView.as_view(), name='class-enroll'),
    path('lessons/', LessonListCreateView.as_view(), name='lesson-list-create'),
    path('lessons/<int:pk>/', LessonDetailView.as_view(), name='lesson-detail'),
    path('lesson-problems/', LessonProblemListCreateView.as_view(), name='lesson-problem-list-create'),
    path('lesson-problems/<int:lesson_problem_id>/submit/', LessonProblemSubmitView.as_view(), name='lesson-problem-submit'),
]
