from django.db.models.signals import post_save
from django.dispatch import receiver
from submissions.models import Submission
from .models import PlagiarismResult
from .utils import calculate_similarity


@receiver(post_save, sender=Submission)
def check_plagiarism(sender, instance, created, **kwargs):
    if created:
        submissions = Submission.objects.exclude(id=instance.id)
        for other in submissions:
            if instance.user == other.user:
                continue
            score = calculate_similarity(instance.code_file, other.code_file, instance.language)
            flagged = score >= 70
            PlagiarismResult.objects.create(
                submission=instance,
                similar_submission=other,
                similarity_score=score,
                flagged=flagged
            )
