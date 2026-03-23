from rest_framework import serializers
from .models import PlagiarismResult


class PlagiarismResultSerializer(serializers.ModelSerializer):
    submission1 = serializers.IntegerField(source='submission.id', read_only=True)
    submission2 = serializers.IntegerField(source='similar_submission.id', read_only=True)
    similarity = serializers.FloatField(source='similarity_score', read_only=True)

    class Meta:
        model = PlagiarismResult
        fields = ['id', 'submission1', 'submission2', 'similarity', 'flagged', 'created_at']
