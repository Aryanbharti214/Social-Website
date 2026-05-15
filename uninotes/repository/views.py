from django.shortcuts import render,redirect,get_object_or_404
from .models import RepositorySubject,RepositoryMaterial
from django.http import FileResponse
from .forms import RepositoryMaterialForm


# HOME

def repository_home(request):

    branches = [
        'CSE',
        'CSIT',
        'IT',
        'ECE'
    ]

    return render(
        request,
        'repository/repository_home.html',
        {
            'branches': branches
        }
    )


# SEMESTERS

def semester_view(request, branch):

    semesters = range(1, 9)

    return render(
        request,
        'repository/semester_list.html',
        {
            'branch': branch,
            'semesters': semesters
        }
    )

def download_material(request, material_id):

    material = get_object_or_404(
        RepositoryMaterial,
        id=material_id
    )

    return FileResponse(
        material.file.open(),
        as_attachment=True
    )

# SUBJECTS

def subject_view(request, branch, semester):

    subjects = RepositorySubject.objects.filter(
        branch=branch,
        semester=semester
    )

    return render(
        request,
        'repository/subject_list.html',
        {
            'subjects': subjects,
            'branch': branch,
            'semester': semester
        }
    )


# MATERIALS

def material_list(request, subject_id):

    subject = get_object_or_404(
        RepositorySubject,
        id=subject_id
    )

    materials = RepositoryMaterial.objects.filter(
        subject=subject
    )

    return render(
        request,
        'repository/material_list.html',
        {
            'subject': subject,
            'materials': materials
        }
    )


# UPLOAD

def upload_material(request):

    if request.method == 'POST':

        form = RepositoryMaterialForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            return redirect(
                'repository_home'
            )

    else:

        form = RepositoryMaterialForm()

    return render(
        request,
        'repository/upload_material.html',
        {
            'form': form
        }
    )