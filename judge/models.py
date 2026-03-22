from django.db import models
from submissions.models import Submission


class JudgeLog(models.Model):
    submission = models.ForeignKey(Submission, on_delete=models.CASCADE, related_name='logs')
    status = models.CharField(max_length=30)
    output = models.TextField(blank=True, null=True)
    error = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Log for Submission #{self.submission.id} - {self.status}"
