from django.db import models

class Problem(models.Model):
    title=models.CharField(max_length=500)
    description=models.TextField()
    difficulty=models.CharField(
        max_length=20,
        choices=[
    ('Easy','Easy'),
    ('Medium','Medium'),
    ('Hard','Hard')
        ]
    )
    example_input=models.TextField()
    example_output=models.TextField()
    example_explation=models.TextField()
    constraints=models.TextField(blank=True,null=True)
    def __str__(self):
         return self.title


class Submission(models.Model):
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE)
    user_name = models.CharField(max_length=100)
    code = models.TextField()
    language = models.CharField(max_length=30)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user_name} - {self.problem.title} - {self.status}"

class TestCase(models.Model):
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE, related_name='testcases')
    input_data = models.TextField()
    expected_output = models.TextField()
    is_hidden = models.BooleanField(default=True)  

    def __str__(self):
        return f"TestCase for {self.problem.title} (Hidden: {self.is_hidden})"
# Create your models here.
