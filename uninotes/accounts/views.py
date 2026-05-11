from django.shortcuts import render,redirect
from notes.models import Note
# Create your views here.
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from assignments.models import Assignment
from announcements.models import Announcement
from .forms import (
    StudentSignupForm,
    ProfessorSignupForm
)

from .models import User

from classroom.models import Classroom,Subject


def student_signup(request):

    form = StudentSignupForm()

    if request.method == 'POST':

        form = StudentSignupForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            user = form.save(commit=False)

            user.role = 'student'

            user.save()

            # AUTO CLASSROOM LINKING

            classroom = Classroom.objects.filter(
                section__iexact=user.section.strip()
            ).first()

            if classroom:

                classroom.students.add(user)

                classroom.save()

            login(request, user)

            return redirect('dashboard')

    context = {
        'form': form
    }

    return render(
        request,
        'accounts/student_signup.html',
        context
    )

def professor_signup(request):

    form = ProfessorSignupForm()

    if request.method == 'POST':

        form = ProfessorSignupForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            user = form.save(commit=False)

            user.role = 'professor'

            user.save()

            login(request, user)

            return redirect('dashboard')

    context = {
        'form': form
    }

    return render(
        request,
        'accounts/professor_signup.html',
        context
    )


@login_required
def dashboard(request):

    user = request.user

    classroom = None
    classrooms = None
    subjects = None

    # RECENT NOTES
    recent_notes = Note.objects.order_by(
        '-created_at'
    )[:5]

    # NOTIFICATIONS
    notifications = user.notifications.order_by(
        '-created_at'
    )[:10]

    unread_notifications = user.notifications.filter(
        is_read=False
    ).count()

    # STUDENT DASHBOARD
    if user.role == 'student':

        classroom = Classroom.objects.filter(
            students=user
        ).first()

        if classroom:

            subjects = classroom.subjects.all()

    # PROFESSOR DASHBOARD
    elif user.role == 'professor':

        classrooms = Classroom.objects.all()

        subjects = Subject.objects.filter(
            professor=user
        ).select_related(
            'semester',
            'classroom'
        )

    # COUNTS
    total_notes = Note.objects.count()

    total_assignments = Assignment.objects.count()

    total_announcements = Announcement.objects.count()

    context = {

        'classroom': classroom,

        'classrooms': classrooms,

        'subjects': subjects,

        'recent_notes': recent_notes,

        'notifications': notifications,

        'unread_notifications': unread_notifications,

        'total_notes': total_notes,

        'total_assignments': total_assignments,

        'total_announcements': total_announcements,
    }

    return render(
        request,
        'accounts/dashboard.html',
        context
    )