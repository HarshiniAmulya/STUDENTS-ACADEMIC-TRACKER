from django.db import models
from users.models import StudentProfile


class LearningAnalytics(models.Model):
    student = models.OneToOneField(StudentProfile, on_delete=models.CASCADE, related_name='learning_analytics')
    total_study_hours = models.FloatField(default=0)
    average_score = models.FloatField(default=0)
    subjects_studied = models.TextField(default='', help_text="Comma-separated subjects")
    last_updated = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Analytics - {self.student.user.email}"


class PerformanceMetric(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='performance_metrics')
    date = models.DateField()
    test_score = models.FloatField()
    subject = models.CharField(max_length=100)
    
    class Meta:
        unique_together = ('student', 'date', 'subject')
    
    def __str__(self):
        return f"{self.student.user.email} - {self.subject} - {self.test_score}%"
