from django.urls import path
from .views import JudgeStatusView, CodeSubmitView


urlpatterns = [
    path('submit/', CodeSubmitView.as_view(), name='submit-code'),
    path('status/<int:submission_id>/', JudgeStatusView.as_view(), name='submission-status'),
]
