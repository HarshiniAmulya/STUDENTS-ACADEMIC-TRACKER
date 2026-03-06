from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import AttendanceRecord, Section
from .forms import AttendanceForm


@login_required
def attendance_view(request):
    if request.user.is_student:
        # Show student's attendance
        student_profile = request.user.studentprofile
        attendance = AttendanceRecord.objects.filter(student=student_profile).order_by('-date')
        total = attendance.count()
        present = attendance.filter(present=True).count()
        percentage = (present / total * 100) if total > 0 else 0
        context = {'attendance': attendance, 'total': total, 'present': present, 'percentage': percentage}
        return render(request, 'attendance/student_attendance.html', context)
    
    elif request.user.is_teacher:
        # Show teacher's sections and mark attendance
        teacher_profile = request.user.teacherprofile
        sections = Section.objects.filter(teacher=teacher_profile)
        context = {'sections': sections}
        return render(request, 'attendance/teacher_attendance.html', context)


@login_required
def mark_attendance(request, section_id):
    if not request.user.is_teacher:
        return redirect('dashboard')
    
    section = Section.objects.get(id=section_id)
    if request.method == 'POST':
        date = request.POST.get('date')
        student_ids = request.POST.getlist('student_ids')
        for student_id in student_ids:
            if f'present_{student_id}' in request.POST:
                attendance, _ = AttendanceRecord.objects.get_or_create(
                    student_id=student_id,
                    section=section,
                    date=date
                )
                attendance.present = True
                attendance.save()
            else:
                attendance, _ = AttendanceRecord.objects.get_or_create(
                    student_id=student_id,
                    section=section,
                    date=date
                )
                attendance.present = False
                attendance.save()
        return redirect('attendance')
    
    students = section.studentprofile_set.all()
    context = {'section': section, 'students': students}
    return render(request, 'attendance/mark_attendance.html', context)
