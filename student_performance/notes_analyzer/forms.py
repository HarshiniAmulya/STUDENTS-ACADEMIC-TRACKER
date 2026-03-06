from django import forms
from .models import NotesFile


class NotesUploadForm(forms.ModelForm):
    class Meta:
        model = NotesFile
        fields = ['subject', 'uploaded_file']
