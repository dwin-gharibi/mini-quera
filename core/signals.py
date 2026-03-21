from django.dispatch import Signal

class BaseJudgingSignal(Signal):
    def __init__(self):
        super().__init__()

judge_signal = BaseJudgingSignal()
