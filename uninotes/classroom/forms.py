from django import forms
from .models import Classroom, Subject, Semester


class ClassroomForm(forms.ModelForm):

    class Meta:

        model = Classroom

        fields = [
            'section',
            'branch',
            'semester',
        ]

class SubjectForm(forms.ModelForm):

    semester = forms.ModelChoiceField(

        queryset=Semester.objects.all(),

        empty_label="Select Semester",

        widget=forms.Select(attrs={
            'class': 'w-full border border-gray-300 rounded-2xl px-5 py-4 bg-white focus:outline-none focus:ring-2 focus:ring-blue-500 appearance-none'
        })
    )

    class Meta:

        model = Subject

        fields = [
            'name',
            'code',
            'semester'
        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded-2xl px-5 py-4',
                'placeholder': 'Subject Name'
            }),

            'code': forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded-2xl px-5 py-4',
                'placeholder': 'Subject Code'
            }),
        }

