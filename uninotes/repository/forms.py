from django import forms

from .models import RepositoryMaterial


class RepositoryMaterialForm(forms.ModelForm):

    class Meta:
        model = RepositoryMaterial
        fields = ['subject','title','resource_type','description','file']

        widgets = {

            'subject': forms.Select(attrs={
                'class': 'w-full border border-gray-300 rounded-2xl px-5 py-4 focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white'
            }),

            'title': forms.TextInput(attrs={
                'class': 'w-full border border-gray-300 rounded-2xl px-5 py-4 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'placeholder': 'Enter resource title'
            }),

            'resource_type': forms.Select(attrs={
                'class': 'w-full border border-gray-300 rounded-2xl px-5 py-4 focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white'
            }),

            'description': forms.Textarea(attrs={
                'class': 'w-full border border-gray-300 rounded-2xl px-5 py-4 focus:outline-none focus:ring-2 focus:ring-blue-500',
                'rows': 5,
                'placeholder': 'Write resource description'
            }),

            'file': forms.ClearableFileInput(attrs={
                'class': 'w-full text-gray-700'
            }),
        }