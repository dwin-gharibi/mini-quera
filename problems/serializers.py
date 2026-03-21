from rest_framework import serializers
from .models import Problem, TestCase


class TestCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestCase
        fields = ['id', 'input_data', 'expected_output', 'is_sample']


class ProblemSerializer(serializers.ModelSerializer):
    testcases = TestCaseSerializer(many=True, read_only=True)

    class Meta:
        model = Problem
        fields = ['id', 'title', 'description', 'input_description', 'output_description', 'time_limit', 'memory_limit', 'testcases']


class ProblemCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Problem
        fields = ['id', 'title', 'description', 'input_description', 'output_description', 'time_limit', 'memory_limit']

    def validate_time_limit(self, value):
        if value <= 0:
            raise serializers.ValidationError("Time limit must be greater than 0 seconds.")
        return value

    def validate_memory_limit(self, value):
        if value <= 0:
            raise serializers.ValidationError("Memory limit must be greater than 0 MB.")
        return value


class TestCaseCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = TestCase
        fields = ['id', 'problem', 'input_data', 'expected_output', 'is_sample']
