from django.shortcuts import render
from notifications.models import Notification
# Create your views here.
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required

from .models import Assignment, Submission
from .forms import (
    AssignmentForm,
    SubmissionForm
)

from classroom.models import Subject


@login_required
def subject_assignments(request, subject_id):

    subject = get_object_or_404(
        Subject,
        id=subject_id
    )

    assignments = Assignment.objects.filter(
        subject=subject
    ).order_by('-created_at')

    context = {
        'subject': subject,
        'assignments': assignments
    }

    return render(
        request,
        'assignments/subject_assignments.html',
        context
    )


@login_required
def create_assignment(request, subject_id):

    subject = get_object_or_404(
        Subject,
        id=subject_id
    )

    # ONLY SUBJECT PROFESSOR

    if request.user != subject.professor:

        return redirect('dashboard')

    form = AssignmentForm()

    if request.method == 'POST':

        form = AssignmentForm(request.POST)

        if form.is_valid():

            assignment = form.save(commit=False)

            assignment.subject = subject

            assignment.created_by = request.user

            assignment.save()
            students = subject.classroom.students.all()

            for student in students:

                Notification.objects.create(

                    user=student,

                    title='New Assignment',

                    message=f'New assignment "{assignment.title}" added in {subject.name}',

                    notification_type='assignment'
                )
            return redirect(
                'subject_assignments',
                subject.id
            )

    context = {
        'form': form,
        'subject': subject
    }

    return render(
        request,
        'assignments/create_assignment.html',
        context
    )


@login_required
def assignment_detail(request, pk):

    assignment = get_object_or_404(
        Assignment,
        id=pk
    )

    submission = None

    if request.user.role == 'student':

        submission = Submission.objects.filter(
            assignment=assignment,
            student=request.user
        ).first()

    submissions = None

    if request.user == assignment.subject.professor:

        submissions = Submission.objects.filter(
            assignment=assignment
        )

    context = {
        'assignment': assignment,
        'submission': submission,
        'submissions': submissions
    }

    return render(
        request,
        'assignments/assignment_detail.html',
        context
    )


@login_required
def submit_assignment(request, pk):

    assignment = get_object_or_404(
        Assignment,
        id=pk
    )

    existing_submission = Submission.objects.filter(
        assignment=assignment,
        student=request.user
    ).first()

    if existing_submission:

        return redirect(
            'assignment_detail',
            assignment.id
        )

    form = SubmissionForm()

    if request.method == 'POST':

        form = SubmissionForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            submission = form.save(commit=False)

            submission.assignment = assignment

            submission.student = request.user

            submission.save()

            return redirect(
                'assignment_detail',
                assignment.id
            )

    context = {
        'form': form,
        'assignment': assignment
    }

    return render(
        request,
        'assignments/submit_assignment.html',
        context
    )