from django.urls import path
from . import views

app_name = 'fixtures'

urlpatterns = [
    path('', views.fixture_list, name='fixture_list'),
    # Specific routes first
    path('create/', views.fixture_create, name='fixture_create'),
    path('auto-generate/', views.fixture_auto_generate, name='fixture_auto_generate'),
    # Parameterized routes after specific ones
    path('<int:pk>/edit/', views.fixture_edit, name='fixture_edit'),
    path('<int:pk>/delete/', views.fixture_delete, name='fixture_delete'),
]

