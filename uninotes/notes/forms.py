from django import forms
from .models import Note


class NoteForm(forms.ModelForm):

    class Meta:

        model = Note

        fields = [
            'title',
            'description',
            'category',
            'file',
        ]

    def clean_file(self):

        file = self.cleaned_data.get('file')

        allowed_extensions = [
            '.pdf',
            '.docx',
            '.ppt',
            '.pptx',
            '.zip'
        ]

        if file:

            extension = file.name.lower()

            valid = False

            for ext in allowed_extensions:

                if extension.endswith(ext):

                    valid = True

                    break

            if not valid:

                raise forms.ValidationError(
                    'Only PDF, DOCX, PPT and ZIP files are allowed.'
                )

            # LIMIT SIZE (20MB)

            if file.size > 20 * 1024 * 1024:

                raise forms.ValidationError(
                    'File size must be below 20MB.'
                )

        return file