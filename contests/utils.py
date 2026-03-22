from collections import defaultdict
from .models import ContestSubmission


def calculate_standings(contest):
    user_scores = defaultdict(float)
    for cs in ContestSubmission.objects.filter(contest=contest):
        user_scores[cs.user] += cs.points

    standings = [{'user': user.username, 'score': score} for user, score in user_scores.items()]
    standings.sort(key=lambda x: x['score'], reverse=True)
    return standings
