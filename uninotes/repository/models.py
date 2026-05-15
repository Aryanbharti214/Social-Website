from django.db import models


class RepositorySubject(models.Model):

    BRANCH_CHOICES = (
        ('CSE', 'CSE'),
        ('CSIT', 'CSIT'),
        ('IT', 'IT'),
        ('ECE', 'ECE'),
    )
    name = models.CharField(max_length=255)
    branch = models.CharField(
        max_length=20,
        choices=BRANCH_CHOICES
    )
    semester = models.IntegerField()

    def __str__(self):

        return f"{self.name} - Sem {self.semester}"


class RepositoryMaterial(models.Model):

    RESOURCE_TYPES = (
        ('notes', 'Notes'),
        ('pyq', 'PYQ'),
        ('assignment', 'Assignment'),
        ('solution', 'Assignment Solution'),
        ('book', 'Book'),
        ('lesson', 'Lesson Plan'),
    )

    subject = models.ForeignKey(
        RepositorySubject,
        on_delete=models.CASCADE,
        related_name='materials'
    )
    title = models.CharField(max_length=255)
    resource_type = models.CharField(
        max_length=30,
        choices=RESOURCE_TYPES
    )

    description = models.TextField(blank=True)

    file = models.FileField(
        upload_to='repository/'
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.title