from django.urls import path
from . import views

urlpatterns = [
    path('reminders/', views.reminders_view, name='reminders'),
    path('reminders/add/', views.add_reminder, name='add_reminder'),
    path('alerts/', views.alerts_view, name='alerts'),
    path('progress/', views.progress_status, name='progress'),
]
