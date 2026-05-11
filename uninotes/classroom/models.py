from django.db import models

# Create your models here.
from accounts.models import User
class Branch(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    def __str__(self):

        return self.name


class Semester(models.Model):

    number = models.PositiveIntegerField()

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name='semesters'
    )

    def __str__(self):

        return f'{self.branch.name} - Semester {self.number}'

class Classroom(models.Model):

    section = models.CharField(max_length=20)

    branch = models.CharField(max_length=50)

    semester = models.IntegerField()

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='created_classrooms'
    )

    students = models.ManyToManyField(
        User,
        related_name='student_classrooms',
        blank=True
    )

    professors = models.ManyToManyField(
        User,
        related_name='professor_classrooms',
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.section}"
    

class Subject(models.Model):

    name = models.CharField(max_length=255)

    code = models.CharField(max_length=50)

    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE,
        related_name='subjects'
    )

    professor = models.ForeignKey(
        'accounts.User',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    classroom = models.ForeignKey(
        'Classroom',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='subjects'
    )

    def __str__(self):

        return self.name