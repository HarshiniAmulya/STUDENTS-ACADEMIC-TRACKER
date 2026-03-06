from django.urls import path
from . import views

urlpatterns = [
    path('', views.attendance_view, name='attendance'),
    path('mark/<int:section_id>/', views.mark_attendance, name='mark_attendance'),
]
