"""Exams models skeleton: Test, Question, Option, Assignment, Submission, Answer."""

from django.db import models
from django.conf import settings
from accounts.models import StudentProfile


class Test(models.Model):
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'teacher'}
    )

    title = models.CharField(max_length=255)
    instructions = models.TextField()
    duration_minutes = models.PositiveIntegerField(help_text="Duration in minutes")
    total_marks = models.PositiveIntegerField()

    is_active = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Question(models.Model):
    test = models.ForeignKey(
        Test,
        on_delete=models.CASCADE,
        related_name='questions'
    )

    text = models.TextField()
    marks = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"Question {self.id} (Test: {self.test.title})"


class Option(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name='options'
    )

    text = models.CharField(max_length=255)
    is_correct = models.BooleanField(default=False)

    def __str__(self):
        return f"Option for Q{self.question.id}"


class Assignment(models.Model):
    test = models.ForeignKey(Test, on_delete=models.CASCADE)
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    assigned_at = models.DateTimeField(auto_now_add=True)

    is_completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ('test', 'student')

    def __str__(self):
        return f"{self.student.user.registration_number} → {self.test.title}"


class Submission(models.Model):
    assignment = models.OneToOneField(
        Assignment,
        on_delete=models.CASCADE,
        related_name="submission"
    )

    started_at = models.DateTimeField()
    submitted_at = models.DateTimeField(null=True, blank=True)

    score = models.PositiveIntegerField(default=0)
    is_completed = models.BooleanField(default=False)

    is_result_published = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.assignment.student} → {self.assignment.test}"


class Answer(models.Model):
    submission = models.ForeignKey(
        Submission,
        on_delete=models.CASCADE,
        related_name='answers'
    )

    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    selected_option = models.ForeignKey(
        Option,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Answer: {self.question.id} (Submission {self.submission.id})"
