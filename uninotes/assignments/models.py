from django.db import models
from django.contrib.auth import get_user_model

from classroom.models import Subject


User = get_user_model()


class Assignment(models.Model):

    title = models.CharField(max_length=255)

    description = models.TextField()

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='assignments'
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    due_date = models.DateTimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Submission(models.Model):

    assignment = models.ForeignKey(
        Assignment,
        on_delete=models.CASCADE,
        related_name='submissions'
    )

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    file = models.FileField(
        upload_to='submissions/'
    )

    submitted_at = models.DateTimeField(auto_now_add=True)

    marks = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    feedback = models.TextField(
        blank=True
    )

    def __str__(self):
        return f"{self.student.username} - {self.assignment.title}"