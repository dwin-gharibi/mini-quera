from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Submission
from core.signals import judge_signal


@receiver(post_save, sender=Submission)
def fire_judge_signal(sender, instance, created, **kwargs):
    if created:
        judge_signal.send(sender=sender, submission_id=instance.id)
