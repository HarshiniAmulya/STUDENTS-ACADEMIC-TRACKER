# placeholder file to demonstrate attendance model
from django.db import models
from users.models import StudentProfile, TeacherProfile


class AttendanceRecord(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE)
    date = models.DateField()
    present = models.BooleanField(default=False)
    section = models.CharField(max_length=10)

    class Meta:
        unique_together = ('student', 'date')

    def __str__(self):
        return f"{self.student} - {self.date} - {'P' if self.present else 'A'}"