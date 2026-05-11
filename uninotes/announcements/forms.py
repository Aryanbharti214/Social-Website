from django import forms
from .models import Announcement


class AnnouncementForm(forms.ModelForm):

    class Meta:

        model = Announcement

        fields = [
            'title',
            'content'
        ]

        widgets = {

            'title': forms.TextInput(
                attrs={
                    'class': '''
                    w-full p-5 rounded-2xl border border-gray-300
                    focus:outline-none focus:ring-2 focus:ring-blue-500
                    text-lg
                    '''
                }
            ),

            'content': forms.Textarea(
                attrs={
                    'rows': 8,
                    'class': '''
                    w-full p-5 rounded-2xl border border-gray-300
                    focus:outline-none focus:ring-2 focus:ring-blue-500
                    text-lg
                    '''
                }
            ),
        }