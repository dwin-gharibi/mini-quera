from django.db import models
from submissions.models import Submission


class PlagiarismResult(models.Model):
    submission = models.ForeignKey(Submission, on_delete=models.CASCADE, related_name='plagiarism_results')
    similar_submission = models.ForeignKey(Submission, on_delete=models.CASCADE, related_name='similar_to_results')
    similarity_score = models.FloatField(help_text='Similarity percentage between 0 and 100')
    flagged = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('submission', 'similar_submission')

    def __str__(self):
        return f"{self.submission} ↔ {self.similar_submission} | {self.similarity_score}%"
