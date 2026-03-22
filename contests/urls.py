from django.urls import path
from .views import ContestStandingsLiveView, ContestCreateView, ContestDetailView, ContestListView


urlpatterns = [
    path('', ContestListView.as_view(), name='contest-list'),
    path('create/', ContestCreateView.as_view(), name='contest-create'),
    path('<int:pk>/', ContestDetailView.as_view(), name='contest-detail'),
    path('<int:contest_id>/standings/live/', ContestStandingsLiveView.as_view(), name='contest-standings-live'),
]
