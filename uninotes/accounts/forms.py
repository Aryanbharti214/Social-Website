from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


BRANCH_CHOICES = [
    ('CSE', 'CSE'),
    ('CSIT', 'CSIT'),
    ('IT', 'IT'),
    ('ETC', 'ETC'),
]


class StudentSignupForm(UserCreationForm):

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'reg_no',
            'section',
            'branch',
            'semester',
            'profile_picture',
            'password1',
            'password2',
        ]


class ProfessorSignupForm(UserCreationForm):

    class Meta:
        model = User

        fields = [
            'username',
            'email',
            'branch',
            'profile_picture',
            'password1',
            'password2',
        ]