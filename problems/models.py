from django.db import models


class Problem(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    input_description = models.TextField()
    output_description = models.TextField()
    time_limit = models.FloatField(help_text='Time limit in seconds', default=1.0)
    memory_limit = models.IntegerField(help_text='Memory limit in MB', default=128)

    def __str__(self):
        return self.title


class TestCase(models.Model):
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, related_name='testcases')
    input_data = models.TextField()
    expected_output = models.TextField()
    is_sample = models.BooleanField(default=False)

    def __str__(self):
        return f"TestCase #{self.id} for {self.problem.title}"
