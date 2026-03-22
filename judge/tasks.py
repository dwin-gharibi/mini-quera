from celery import shared_task
from submissions.models import Submission
from problems.models import Problem
from judge.models import JudgeLog
import docker
import time
import tempfile
import os
import re

JUDGE_CONTAINER_NAME = os.getenv("JUDGE_CONTAINER", "judge_worker")

LANGUAGE_CONFIG = {
    "python": {"file": "code.py", "cmd": "python3 /judge/{file}"},
    "c": {"file": "code.c", "cmd": "gcc /judge/{file} -o /judge/a.out && /judge/a.out"},
    "cpp": {"file": "code.cpp", "cmd": "g++ /judge/{file} -o /judge/a.out && /judge/a.out"},
    "java": {"file": "Main.java", "cmd": "javac /judge/{file} && java -cp /judge Main"},
}

@shared_task(bind=True, max_retries=3, default_retry_delay=5)
def judge_submission_task(self, submission_id):
    submission = Submission.objects.get(id=submission_id)
    problem = submission.problem
    language = submission.language.lower()
    code = submission.code_file.read().decode()

    if language not in LANGUAGE_CONFIG:
        submission.status = "ERROR"
        submission.error = f"Language {language} not supported"
        submission.save()
        return

    cfg = LANGUAGE_CONFIG[language]
    file_name = cfg["file"]
    run_cmd = cfg["cmd"].format(file=file_name)

    client = docker.from_env()
    try:
        start_time = time.time()
        results_by_id = {}
        all_passed = True

        with tempfile.TemporaryDirectory() as tmpdir:
            code_path = os.path.join(tmpdir, file_name)
            with open(code_path, "w") as f:
                f.write(code)

            client.containers.get(JUDGE_CONTAINER_NAME).put_archive(
                path="/judge",
                data=create_tar_archive(tmpdir)
            )

            for testcase in problem.testcases.all():
                cmd = f"/bin/bash -c \"echo '{testcase.input_data}' | {run_cmd}\""
                exec_result = client.containers.get(JUDGE_CONTAINER_NAME).exec_run(
                    cmd,
                    demux=True,
                    stdin=False,
                    tty=False,
                    stdout=True,
                    stderr=True
                )
                stdout, stderr = exec_result.output
                output = stdout.decode().strip() if stdout else ""
                err = stderr.decode().strip() if stderr else ""
                passed = normalize(output) == normalize(testcase.expected_output.strip())
                if not passed:
                    all_passed = False
                results_by_id[testcase.id] = {
                    "passed": passed,
                    "output": output,
                    "expected": testcase.expected_output.strip(),
                    "error": err
                }

        submission.status = "ACCEPTED" if all_passed else "FAILED"
        submission.output = format_results(results_by_id)
        submission.execution_time = round(time.time() - start_time, 3)
        submission.error = None

        JudgeLog.objects.create(
            submission=submission,
            status=submission.status,
            output=submission.output,
            error=submission.error
        )
        submission.save()

    except Exception as e:
        submission.status = "ERROR"
        submission.error = str(e)
        submission.save()
        JudgeLog.objects.create(
            submission=submission,
            status="ERROR",
            output="",
            error=str(e)
        )
        raise self.retry(exc=e)


def normalize(s):
    return "\n".join(line.strip() for line in s.replace("\r\n", "\n").replace("\r", "\n").split("\n")).strip()


def format_results(results_by_id):
    lines = []
    for tid, r in results_by_id.items():
        status = "PASS" if r["passed"] else "FAIL"
        lines.append(f"TestCase #{tid}: {status}")
        if not r["passed"]:
            lines.append(f"  Expected: {r['expected']}")
            lines.append(f"  Got: {r['output']}")
            if r["error"]:
                lines.append(f"  Error: {r['error']}")
    return "\n".join(lines)


def create_tar_archive(src_dir):
    import io, tarfile
    tar_stream = io.BytesIO()
    with tarfile.open(fileobj=tar_stream, mode="w") as tar:
        for file_name in os.listdir(src_dir):
            tar.add(os.path.join(src_dir, file_name), arcname=file_name)
    tar_stream.seek(0)
    return tar_stream.read()
