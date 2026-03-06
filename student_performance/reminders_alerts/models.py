from django.db import models
from users.models import StudentProfile, TeacherProfile


class Reminder(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='reminders')
    title = models.CharField(max_length=200)
    description = models.TextField()
    reminder_date = models.DateTimeField()
    sent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title} - {self.student.user.email}"


class Alert(models.Model):
    ALERT_TYPES = [
        ('low_attendance', 'Low Attendance'),
        ('low_performance', 'Low Performance'),
        ('pending_task', 'Pending Task'),
        ('exam_coming', 'Exam Coming'),
    ]
    
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='alerts')
    alert_type = models.CharField(max_length=20, choices=ALERT_TYPES)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.alert_type} - {self.student.user.email}"


class ProgressStatus(models.Model):
    student = models.OneToOneField(StudentProfile, on_delete=models.CASCADE, related_name='progress_status')
    overall_score = models.FloatField(default=0)
    attendance_percentage = models.FloatField(default=0)
    study_hours_this_week = models.FloatField(default=0)
    tasks_completed = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Progress - {self.student.user.email}"
