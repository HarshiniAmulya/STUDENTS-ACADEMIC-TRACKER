from django.urls import path
from . import views

urlpatterns = [
    path('', views.analytics_dashboard, name='analytics_dashboard'),
    path('subject/<str:subject>/', views.subject_performance, name='subject_performance'),
]
