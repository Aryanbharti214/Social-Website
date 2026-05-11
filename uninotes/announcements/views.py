from django.shortcuts import render
from notifications.models import Notification
# Create your views here.
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required

from .models import Announcement
from .forms import AnnouncementForm

from classroom.models import Classroom


@login_required
def classroom_announcements(request, classroom_id):

    classroom = get_object_or_404(
        Classroom,
        id=classroom_id
    )

    announcements = Announcement.objects.filter(
        classroom=classroom
    ).order_by('-created_at')

    context = {
        'classroom': classroom,
        'announcements': announcements
    }

    return render(
        request,
        'announcements/classroom_announcements.html',
        context
    )


@login_required
def create_announcement(request, classroom_id):

    classroom = get_object_or_404(
        Classroom,
        id=classroom_id
    )

    if request.user.role != 'professor':

        return redirect('dashboard')

    form = AnnouncementForm()

    if request.method == 'POST':

        form = AnnouncementForm(request.POST)

        if form.is_valid():

            announcement = form.save(commit=False)

            announcement.classroom = classroom

            announcement.created_by = request.user

            announcement.save()
            students = classroom.students.all()

            for student in students:

                Notification.objects.create(

                    user=student,

                    title='New Announcement',

                    message=f'{announcement.title}',

                    notification_type='announcement'
                )
            return redirect(
                'classroom_announcements',
                classroom.id
            )

    context = {
        'form': form,
        'classroom': classroom
    }

    return render(
        request,
        'announcements/create_announcement.html',
        context
    )