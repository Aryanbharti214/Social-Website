from django import forms
from .models import Classroom, Subject


class ClassroomForm(forms.ModelForm):

    class Meta:

        model = Classroom

        fields = [
            'section',
            'branch',
            'semester',
        ]


class SubjectForm(forms.ModelForm):

    class Meta:

        model = Subject

        fields = [
            'name',
            'code',
            'semester',
        ]

        widgets = {

            'name': forms.TextInput(
                attrs={
                    'class': '''
                    w-full p-4 rounded-2xl border
                    border-gray-300
                    '''
                }
            ),

            'code': forms.TextInput(
                attrs={
                    'class': '''
                    w-full p-4 rounded-2xl border
                    border-gray-300
                    '''
                }
            ),

            'semester': forms.Select(
                attrs={
                    'class': '''
                    w-full p-4 rounded-2xl border
                    border-gray-300
                    '''
                }
            ),
        }