from rest_framework import serializers
from .models import JudgeLog

class JudgeLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = JudgeLog
        fields = '__all__'
