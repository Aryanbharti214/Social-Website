from django.urls import path

from .views import (
    upload_note,
    subject_notes,
    note_detail,
    download_note,
    delete_note
)

urlpatterns = [

    path('subject/<int:subject_id>/',subject_notes,name='subject_notes'),
    path('subject/<int:subject_id>/upload/',upload_note,name='upload_note'),

    path('<int:pk>/',note_detail,name='note_detail'),

    path('<int:pk>/download/',download_note,name='download_note'),
    path('<int:pk>/delete/',delete_note,name='delete_note'),
]