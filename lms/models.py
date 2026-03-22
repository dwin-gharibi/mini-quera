from django.db import models
from django.conf import settings
from problems.models import Problem


class Class(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='classes')
    students = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='enrolled_classes', blank=True)

    def __str__(self):
        return self.name


class Lesson(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='lessons')

    def __str__(self):
        return f"{self.title} ({self.class_obj.name})"


class LessonProblem(models.Model):
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='lesson_problems')
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.problem.title} in {self.lesson.title}"
