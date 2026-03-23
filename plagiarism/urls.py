from django.urls import path
from .views import PlagiarismListView, RunPlagiarismView


urlpatterns = [
    path('run/', RunPlagiarismView.as_view(), name='run-plagiarism'),
    path('results/', PlagiarismListView.as_view(), name='plagiarism-results'),
]
