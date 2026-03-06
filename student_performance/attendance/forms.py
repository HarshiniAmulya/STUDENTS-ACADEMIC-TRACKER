from django import forms
from .models import AttendanceRecord, Section


class AttendanceForm(forms.ModelForm):
    class Meta:
        model = AttendanceRecord
        fields = ['student', 'section', 'date', 'present']
