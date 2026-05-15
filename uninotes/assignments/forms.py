from django import forms
from .models import Assignment, Submission



class SubmissionForm(forms.ModelForm):

    class Meta:
        model = Submission
        fields = ['file']

from django import forms



class AssignmentForm(forms.ModelForm):

    due_date = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={
                "type": "datetime-local",
                "class": """
                    w-full rounded-2xl border border-gray-300
                    px-5 py-4 text-lg text-gray-700
                    bg-white shadow-sm
                    focus:outline-none focus:ring-4
                    focus:ring-blue-100 focus:border-blue-500
                    transition
                """
            }
        )
    )

    class Meta:
        model = Assignment
        fields = ['title','description','due_date',]

        widgets = {

            'title': forms.TextInput(
                attrs={
                    'placeholder': 'Enter assignment title',
                    'class': """
                        w-full rounded-2xl border border-gray-300
                        px-5 py-4 text-lg text-gray-700
                        bg-white shadow-sm
                        focus:outline-none focus:ring-4
                        focus:ring-blue-100 focus:border-blue-500
                        transition
                    """
                }
            ),

            'description': forms.Textarea(
                attrs={
                    'placeholder': 'Enter assignment description...',
                    'rows': 8,
                    'class': """
                        w-full rounded-2xl border border-gray-300
                        px-5 py-4 text-lg text-gray-700
                        bg-white shadow-sm resize-none
                        focus:outline-none focus:ring-4
                        focus:ring-blue-100 focus:border-blue-500
                        transition
                    """
                }
            ),
        }