from django.urls import path

from .views import (
    classroom_announcements,
    create_announcement
)

urlpatterns = [

    path(
        'classroom/<int:classroom_id>/',
        classroom_announcements,
        name='classroom_announcements'
    ),

    path(
        'classroom/<int:classroom_id>/create/',
        create_announcement,
        name='create_announcement'
    ),
]