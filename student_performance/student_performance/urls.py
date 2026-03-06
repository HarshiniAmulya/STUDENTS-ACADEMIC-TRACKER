from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('users.urls')),
    path('attendance/', include('attendance.urls')),
    path('notes/', include('notes_analyzer.urls')),
    path('analytics/', include('analytics.urls')),
    path('study-plan/', include('study_plan.urls')),
    path('', include('reminders_alerts.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
