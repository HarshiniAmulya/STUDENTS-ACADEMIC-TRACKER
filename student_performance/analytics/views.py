from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import LearningAnalytics, PerformanceMetric


@login_required
def analytics_dashboard(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    student = request.user.studentprofile
    analytics, _ = LearningAnalytics.objects.get_or_create(student=student)
    metrics = PerformanceMetric.objects.filter(student=student).order_by('-date')[:10]
    
    context = {
        'analytics': analytics,
        'metrics': metrics,
    }
    return render(request, 'analytics/dashboard.html', context)


@login_required
def subject_performance(request, subject):
    if not request.user.is_student:
        return redirect('dashboard')
    
    student = request.user.studentprofile
    metrics = PerformanceMetric.objects.filter(student=student, subject=subject).order_by('-date')
    
    if metrics.exists():
        average = sum([m.test_score for m in metrics]) / len(metrics)
    else:
        average = 0
    
    context = {
        'subject': subject,
        'metrics': metrics,
        'average': average,
    }
    return render(request, 'analytics/subject_performance.html', context)
