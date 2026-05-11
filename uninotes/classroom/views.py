from django.shortcuts import render,redirect,get_object_or_404

# Create your views here.
from django.contrib.auth.decorators import login_required
from notifications.models import Notification
from .models import Classroom, Subject
from .forms import ClassroomForm, SubjectForm


@login_required
def create_classroom(request):

    if request.user.role != 'professor':
        return redirect('dashboard')

    form = ClassroomForm()

    if request.method == 'POST':

        form = ClassroomForm(request.POST)

        if form.is_valid():

            classroom = form.save(commit=False)

            classroom.created_by = request.user

            classroom.save()

            classroom.professors.add(request.user)

            return redirect(
                'classroom_detail',
                classroom.id
            )

    context = {
        'form': form
    }

    return render(
        request,
        'classroom/create_classroom.html',
        context
    )


@login_required
def classroom_detail(request, pk):

    classroom = get_object_or_404(
        Classroom,
        id=pk
    )

    subjects = Subject.objects.filter(
        classroom=classroom
    )

    context = {
        'classroom': classroom,
        'subjects': subjects
    }

    return render(
        request,
        'classroom/classroom_detail.html',
        context
    )


from notifications.models import Notification


@login_required
def create_subject(request, classroom_id):

    if request.user.role != 'professor':

        return redirect('dashboard')

    classroom = get_object_or_404(
        Classroom,
        id=classroom_id
    )

    form = SubjectForm()

    if request.method == 'POST':

        form = SubjectForm(request.POST)

        if form.is_valid():

            subject = form.save(commit=False)

            
            subject.classroom = classroom

            subject.professor = request.user

            subject.save()

            
            for student in classroom.students.all():

                Notification.objects.create(

                    user=student,

                    title='New Subject Added',

                    message=f'{subject.name} has been added.',

                    notification_type='subject'
                )

            return redirect('dashboard')
        else:

            print(form.errors)

    context = {

        'form': form,

        'classroom': classroom
    }

    return render(
        request,
        'classroom/create_subject.html',
        context
    )