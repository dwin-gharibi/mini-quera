from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from submissions.models import Submission
from submissions.serializers import SubmissionSerializer
from judge.signals import code_submitted
from .serializers import SubmissionStatusSerializer


class CodeSubmitView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, *args, **kwargs):
        serializer = SubmissionSerializer(data=request.data)
        if serializer.is_valid():
            submission = serializer.save(user=request.user)

            code_submitted.send(sender=None, submission=submission)

            return Response({'submission_id': submission.id, 'status': 'submitted'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class JudgeStatusView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request, submission_id, *args, **kwargs):
        try:
            submission = Submission.objects.get(id=submission_id, user=request.user)
        except Submission.DoesNotExist:
            return Response({'error': 'Submission not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = SubmissionStatusSerializer(submission)
        return Response(serializer.data)