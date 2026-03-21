from django.db import models
from django.conf import settings
from problems.models import Problem

class Submission(models.Model):
    LANGUAGE_CHOICES = [
        ('python', 'Python'),
        ('cpp', 'C++'),
        ('java', 'Java'),
    ]

    STATUS_CHOICES = [
        ('PENDING', 'در انتظار'),
        ('RUNNING', 'در حال اجرا'),
        ('ACCEPTED', 'پاس شده'),
        ('WRONG_ANSWER', 'پاسخ نادرست'),
        ('RUNTIME_ERROR', 'خطای زمان اجرا'),
        ('COMPILATION_ERROR', 'خطای کامپایل'),
        ('TIME_LIMIT_EXCEEDED', 'پایان زمان مجاز'),
        ('FAILED', 'ناموفق'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='submissions')
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, related_name='submissions')
    code_file = models.FileField(upload_to='submission_files/')
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES)

    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='PENDING')
    output = models.TextField(blank=True, null=True)
    error = models.TextField(blank=True, null=True)
    execution_time = models.FloatField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Submission #{self.id} by {self.user.username} [{self.language}]"
