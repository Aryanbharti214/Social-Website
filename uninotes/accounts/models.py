from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    ROLE_CHOICES = (
        ('student', 'Student'),
        ('professor', 'Professor'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    reg_no = models.CharField(
        max_length=30,
        unique=True,
        null=True,
        blank=True
    )

    section = models.CharField(
        max_length=20,
        blank=True,
        null=True
    )

    branch = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )

    semester = models.IntegerField(
        blank=True,
        null=True
    )

    profile_picture = models.ImageField(
        upload_to='profiles/',
        blank=True,
        null=True
    )

    bio = models.TextField(blank=True)

    def __str__(self):
        return self.username