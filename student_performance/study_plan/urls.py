from django.urls import path
from . import views

urlpatterns = [
    path('', views.study_plan_view, name='study_plan'),
    path('add/', views.add_study_task, name='add_study_task'),
    path('complete/<int:task_id>/', views.complete_task, name='complete_task'),
]
