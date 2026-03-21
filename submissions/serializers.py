from rest_framework import serializers
from .models import Submission


class SubmissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Submission
        fields = ['id', 'problem', 'code_file', 'language']
        read_only_fields = ['id']

class SubmissionStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Submission
        fields = ['id', 'status', 'output', 'error', 'execution_time', 'created_at']
