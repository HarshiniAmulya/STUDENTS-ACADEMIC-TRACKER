from django.db import models
from users.models import StudentProfile


class NotesFile(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='notes_files')
    subject = models.CharField(max_length=100)
    uploaded_file = models.FileField(upload_to='notes/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
    summary = models.TextField(blank=True, null=True)
    important_topics = models.TextField(blank=True, null=True, help_text="Comma-separated topics")
    
    def __str__(self):
        return f"{self.subject} - {self.student.user.email}"


class VTUPaper(models.Model):
    subject = models.CharField(max_length=100)
    year = models.IntegerField()
    question_bank = models.TextField()
    
    def __str__(self):
        return f"{self.subject} - {self.year}"
