from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .views import (
    student_signup,
    professor_signup,
    dashboard
)

urlpatterns = [

    path(
        'student/signup/',
        student_signup,
        name='student_signup'
    ),

    path(
        'professor/signup/',
        professor_signup,
        name='professor_signup'
    ),

    path(
        'login/',
        LoginView.as_view(
            template_name='accounts/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        LogoutView.as_view(),
        name='logout'
    ),

    path(
        'dashboard/',
        dashboard,
        name='dashboard'
    ),
]