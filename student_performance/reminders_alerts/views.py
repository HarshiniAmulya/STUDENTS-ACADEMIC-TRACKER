from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Reminder, Alert, ProgressStatus
from .forms import ReminderForm


@login_required
def reminders_view(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    student = request.user.studentprofile
    reminders = Reminder.objects.filter(student=student).order_by('reminder_date')
    
    context = {
        'reminders': reminders,
        'pending_reminders': reminders.filter(sent=False),
    }
    return render(request, 'reminders_alerts/reminders.html', context)


@login_required
def add_reminder(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    student = request.user.studentprofile
    
    if request.method == 'POST':
        form = ReminderForm(request.POST)
        if form.is_valid():
            reminder = form.save(commit=False)
            reminder.student = student
            reminder.save()
            return redirect('reminders')
    else:
        form = ReminderForm()
    
    return render(request, 'reminders_alerts/add_reminder.html', {'form': form})


@login_required
def alerts_view(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    student = request.user.studentprofile
    alerts = Alert.objects.filter(student=student).order_by('-created_at')
    
    # Mark alerts as read
    Alert.objects.filter(student=student, is_read=False).update(is_read=True)
    
    context = {
        'alerts': alerts,
        'unread_count': Alert.objects.filter(student=student, is_read=False).count(),
    }
    return render(request, 'reminders_alerts/alerts.html', context)


@login_required
def progress_status(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    student = request.user.studentprofile
    progress, _ = ProgressStatus.objects.get_or_create(student=student)
    
    # Calculate metrics
    from attendance.models import AttendanceRecord
    attendance_records = AttendanceRecord.objects.filter(student=student)
    if attendance_records.exists():
        progress.attendance_percentage = (attendance_records.filter(present=True).count() / attendance_records.count()) * 100
        progress.save()
    
    context = {
        'progress': progress,
    }
    return render(request, 'reminders_alerts/progress.html', context)
