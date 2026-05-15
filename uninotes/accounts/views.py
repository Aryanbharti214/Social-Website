from django.shortcuts import render,redirect
from notes.models import Note
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from assignments.models import Assignment
from announcements.models import Announcement
from .forms import StudentSignupForm,ProfessorSignupForm
from assignments.models import Submission
from django.db.models import Count
from django.contrib.auth import logout
from classroom.models import Classroom
from .models import User

from classroom.models import Classroom,Subject


def student_signup(request):
    form = StudentSignupForm()
    if request.method == 'POST':

        form = StudentSignupForm(request.POST,request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.role = 'student'
            user.save()
            classroom = Classroom.objects.filter(section__iexact=user.section.strip()).first()
            if classroom:
                classroom.students.add(user)
                classroom.save()
            login(request, user)
            return redirect('dashboard')

    context = {
        'form': form
    }

    return render(request,'accounts/student_signup.html',context)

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

    return render(request,'accounts/professor_signup.html',context)


@login_required
def dashboard(request):

    user = request.user

    classroom = None
    classrooms = None
    subjects = None
    room = None
    total_students = 0
    recent_submissions = []
    recent_assignments = []

    recent_notes = Note.objects.order_by('-created_at')[:5]
    notifications = user.notifications.order_by('-created_at')[:10]
    unread_notifications = user.notifications.filter(is_read=False).count()

    upcoming_assignments = []
    recent_announcements = []
    submitted_count = 0

    if user.role == 'student':

        classroom = Classroom.objects.filter(
            students=user
        ).first()

        if classroom:
            subjects = classroom.subjects.all()
            upcoming_assignments = Assignment.objects.filter(subject__classroom=classroom).order_by('due_date')[:5]
            recent_announcements = Announcement.objects.filter(classroom=classroom).order_by('-created_at')[:5]
            submitted_count = Submission.objects.filter(student=user).count()


    elif user.role == 'professor':

        classrooms = Classroom.objects.filter(professors=user)
        room = classrooms.first()
        subjects = Subject.objects.filter(professor=user).select_related('semester','classroom')

        total_students = User.objects.filter(student_classrooms__in=classrooms).distinct().count()
        recent_submissions = Submission.objects.filter(assignment__subject__professor=user).select_related('student','assignment').order_by('-submitted_at')[:5]
        recent_assignments = Assignment.objects.filter(subject__professor=user).order_by('-created_at')[:5]
    total_notes = Note.objects.count()

    total_assignments = Assignment.objects.count()

    total_announcements = Announcement.objects.count()

    context = {
        
        'classroom': classroom,
        'classrooms': classrooms,
        'room': room,
        'subjects': subjects,
        'recent_notes': recent_notes,
        'notifications': notifications,
        'unread_notifications': unread_notifications,
        'total_notes': total_notes,
        'total_assignments': total_assignments,
        'total_announcements': total_announcements,
        'total_students': total_students,
        'recent_submissions': recent_submissions,
        'recent_assignments': recent_assignments,
        'upcoming_assignments': upcoming_assignments,
        'recent_announcements': recent_announcements,
        'submitted_count': submitted_count,

    }

    return render(request,'accounts/dashboard.html',context)



@login_required
def logout_view(request):

    logout(request)

    return redirect('login')
