from django.db import models
from users.models import StudentProfile, TeacherProfile


class Section(models.Model):
    name = models.CharField(max_length=20, unique=True)
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name


class AttendanceRecord(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='attendance_records')
    section = models.ForeignKey(Section, on_delete=models.CASCADE)
    date = models.DateField()
    present = models.BooleanField(default=False)
    
    class Meta:
        unique_together = ('student', 'section', 'date')
    
    def __str__(self):
        return f"{self.student.user.email} - {self.date} - {'Present' if self.present else 'Absent'}"
