from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Class, Lesson, LessonProblem

User = get_user_model()


class ClassSerializer(serializers.ModelSerializer):
    students = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        many=True
    )

    class Meta:
        model = Class
        fields = "__all__"


class LessonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lesson
        fields = "__all__"


class LessonProblemSerializer(serializers.ModelSerializer):
    class Meta:
        model = LessonProblem
        fields = "__all__"
