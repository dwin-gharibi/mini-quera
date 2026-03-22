from core.signals import judge_signal
from judge.tasks import judge_submission_task


def handle_judging_signal(sender, submission_id, **kwargs):
    judge_submission_task.delay(submission_id)

judge_signal.connect(handle_judging_signal)
