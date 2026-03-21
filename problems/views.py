from rest_framework import generics, permissions
from .models import Problem, TestCase
from .serializers import (
    ProblemSerializer,
    ProblemCreateSerializer,
    TestCaseSerializer,
    TestCaseCreateSerializer
)


class ProblemCreateView(generics.CreateAPIView):
    queryset = Problem.objects.all()
    serializer_class = ProblemCreateSerializer
    permission_classes = [permissions.IsAdminUser]


class ProblemListView(generics.ListAPIView):
    queryset = Problem.objects.all()
    serializer_class = ProblemSerializer
    permission_classes = [permissions.AllowAny]


class ProblemDetailView(generics.RetrieveAPIView):
    queryset = Problem.objects.all()
    serializer_class = ProblemSerializer
    permission_classes = [permissions.AllowAny]


class TestCaseCreateView(generics.CreateAPIView):
    queryset = TestCase.objects.all()
    serializer_class = TestCaseCreateSerializer
    permission_classes = [permissions.IsAdminUser]


class TestCaseListView(generics.ListAPIView):
    serializer_class = TestCaseSerializer
    permission_classes = [permissions.IsAdminUser]

    def get_queryset(self):
        problem_id = self.kwargs['problem_id']
        return TestCase.objects.filter(problem_id=problem_id)
