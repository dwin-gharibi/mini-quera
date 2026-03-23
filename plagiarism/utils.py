import ast
from io import StringIO
import tokenize
from submissions.models import Submission
from .models import PlagiarismResult


def run_plagiarism_check(submissions=None):
    if submissions is None:
        submissions = Submission.objects.all()

    PlagiarismResult.objects.filter(submission__in=submissions).delete()

    submissions_list = list(submissions)
    for i, s1 in enumerate(submissions_list):
        for s2 in submissions_list[i+1:]:
            if s1.user == s2.user:
                continue
            from .utils import calculate_similarity
            score = calculate_similarity(s1.code_file, s2.code_file, s1.language)
            flagged = score >= 70
            PlagiarismResult.objects.create(
                submission=s1,
                similar_submission=s2,
                similarity_score=score,
                flagged=flagged
            )

def normalize_python_code(code_str):
    try:
        tree = ast.parse(code_str)
        for node in ast.walk(tree):
            if isinstance(node, ast.Name):
                node.id = 'VAR'
            elif isinstance(node, ast.arg):
                node.arg = 'ARG'
        return ast.dump(tree)
    except Exception:
        tokens = tokenize.generate_tokens(StringIO(code_str).readline)
        return ' '.join(token.string for token in tokens if token.type != tokenize.COMMENT)

def calculate_similarity(file1, file2, language='python'):
    code1 = file1.read().decode('utf-8')
    code2 = file2.read().decode('utf-8')
    file1.seek(0)
    file2.seek(0)

    if language == 'python':
        code1 = normalize_python_code(code1)
        code2 = normalize_python_code(code2)

    from difflib import SequenceMatcher
    ratio = SequenceMatcher(None, code1, code2).ratio()
    return round(ratio * 100, 2)
