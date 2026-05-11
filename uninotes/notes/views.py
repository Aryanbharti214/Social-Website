
# Create your views here.
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)
from notifications.models import Notification
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Note
from .forms import NoteForm

from classroom.models import Subject


@login_required
def upload_note(request, subject_id):

    # ONLY PROFESSORS CAN UPLOAD

    if request.user.role != 'professor':

        return redirect('dashboard')

    subject = get_object_or_404(
        Subject,
        id=subject_id
    )

    form = NoteForm()

    if request.method == 'POST':

        form = NoteForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            note = form.save(commit=False)

            note.subject = subject

            note.uploaded_by = request.user

            note.save()

            # NOTIFICATIONS

            students = subject.classroom.students.all()

            for student in students:

                Notification.objects.create(

                    user=student,

                    title='New Resource Uploaded',

                    message=f'{request.user.username} uploaded "{note.title}" in {subject.name}',

                    notification_type='note'
                )

            return redirect(
                'subject_notes',
                subject.id
            )

    context = {
        'form': form,
        'subject': subject
    }

    return render(
        request,
        'notes/upload_note.html',
        context
    )

@login_required
def subject_notes(request, subject_id):

    subject = get_object_or_404(
        Subject,
        id=subject_id
    )
    category = request.GET.get('category')
    query = request.GET.get('q')

    notes = Note.objects.filter(
        subject=subject
    ).order_by('-created_at')

    if query:

        notes = notes.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query)
        )
    if category:

        notes = notes.filter(
            category=category
        )
    context = {
        'subject': subject,
        'notes': notes
    }

    return render(
        request,
        'notes/subject_notes.html',
        context
    )


@login_required
def note_detail(request, pk):

    note = get_object_or_404(
        Note,
        id=pk
    )

    context = {
        'note': note
    }

    return render(
        request,
        'notes/note_detail.html',
        context
    )


@login_required
def download_note(request, pk):

    note = get_object_or_404(
        Note,
        id=pk
    )

    note.downloads += 1

    note.save()

    return redirect(
        note.file.url
    )


@login_required
def delete_note(request, pk):

    note = get_object_or_404(
        Note,
        id=pk
    )

    # ONLY OWNER CAN DELETE

    if note.uploaded_by != request.user:

        return redirect('dashboard')

    subject_id = note.subject.id

    note.delete()

    return redirect(
        'subject_notes',
        subject_id
    )