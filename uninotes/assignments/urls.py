from django.urls import path

from .views import (
    subject_assignments,
    create_assignment,
    assignment_detail,
    submit_assignment
)

urlpatterns = [

    path(
        'subject/<int:subject_id>/',
        subject_assignments,
        name='subject_assignments'
    ),

    path(
        'subject/<int:subject_id>/create/',
        create_assignment,
        name='create_assignment'
    ),

    path(
        '<int:pk>/',
        assignment_detail,
        name='assignment_detail'
    ),

    path(
        '<int:pk>/submit/',
        submit_assignment,
        name='submit_assignment'
    ),
]