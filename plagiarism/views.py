from rest_framework import generics, permissions
from .models import PlagiarismResult
from .serializers import PlagiarismResultSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status
from .utils import run_plagiarism_check


class RunPlagiarismView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def post(self, request):
        problem_id = request.data.get('problem_id')
        from submissions.models import Submission

        if problem_id:
            submissions = Submission.objects.filter(problem_id=problem_id)
        else:
            submissions = Submission.objects.all()

        run_plagiarism_check(submissions=submissions)
        return Response({'status': 'Plagiarism check completed'}, status=status.HTTP_200_OK)


class PlagiarismListView(generics.ListAPIView):
    queryset = PlagiarismResult.objects.all()
    serializer_class = PlagiarismResultSerializer
    permission_classes = [permissions.IsAdminUser]
