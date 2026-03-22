from django.db.models.signals import post_save
from django.dispatch import receiver
from submissions.models import Submission
from .models import ContestSubmission


@receiver(post_save, sender=Submission)
def update_contest_submission(sender, instance, created, **kwargs):
    if instance.status != 'ACCEPTED':
        return
    contests = instance.problem.contests.all()
    for contest in contests:
        ContestSubmission.objects.get_or_create(
            contest=contest,
            submission=instance,
            user=instance.user,
            problem=instance.problem,
            defaults={'points': 100}
        )
