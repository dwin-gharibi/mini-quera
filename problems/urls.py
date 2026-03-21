from django.urls import path
from .views import (
    ProblemCreateView, ProblemListView, ProblemDetailView,
    TestCaseCreateView, TestCaseListView
)


urlpatterns = [
    path('', ProblemListView.as_view(), name='problem-list'),
    path('create/', ProblemCreateView.as_view(), name='problem-create'),
    path('<int:pk>/', ProblemDetailView.as_view(), name='problem-detail'),
    path('testcases/create/', TestCaseCreateView.as_view(), name='testcase-create'),
    path('<int:problem_id>/testcases/', TestCaseListView.as_view(), name='testcase-list'),
]
