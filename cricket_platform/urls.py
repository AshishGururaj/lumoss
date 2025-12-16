"""
URL configuration for cricket_platform project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('dashboard.urls')),
    path('teams/', include('teams.urls')),
    path('fixtures/', include('fixtures.urls')),
    path('matches/', include('matches.urls')),
]

