from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import StudyPlan, StudyTask
from .forms import StudyTaskForm


@login_required
def study_plan_view(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    student = request.user.studentprofile
    plan, _ = StudyPlan.objects.get_or_create(student=student)
    tasks = plan.tasks.all().order_by('due_date')
    
    context = {
        'plan': plan,
        'tasks': tasks,
        'pending_tasks': tasks.filter(completed=False),
        'completed_tasks': tasks.filter(completed=True),
    }
    return render(request, 'study_plan/view.html', context)


@login_required
def add_study_task(request):
    if not request.user.is_student:
        return redirect('dashboard')
    
    student = request.user.studentprofile
    plan, _ = StudyPlan.objects.get_or_create(student=student)
    
    if request.method == 'POST':
        form = StudyTaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.study_plan = plan
            task.save()
            return redirect('study_plan')
    else:
        form = StudyTaskForm()
    
    return render(request, 'study_plan/add_task.html', {'form': form})


@login_required
def complete_task(request, task_id):
    if not request.user.is_student:
        return redirect('dashboard')
    
    task = StudyTask.objects.get(id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect('study_plan')
