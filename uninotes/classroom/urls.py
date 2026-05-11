from django.urls import path

from .views import (
    create_classroom,
    classroom_detail,
    create_subject
)

urlpatterns = [

    path(
        'create/',
        create_classroom,
        name='create_classroom'
    ),

    path(
        '<int:pk>/',
        classroom_detail,
        name='classroom_detail'
    ),

    path('<int:classroom_id>/subject/create/',create_subject,name='create_subject')
]