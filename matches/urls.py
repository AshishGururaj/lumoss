from django.urls import path
from . import views

app_name = 'matches'

urlpatterns = [
    path('', views.match_list, name='match_list'),
    # Specific routes first to avoid conflicts
    path('create/', views.match_create, name='match_create'),
    path('create/fixture/<int:fixture_pk>/', views.match_create, name='match_create_from_fixture'),
    path('points-table/', views.points_table, name='points_table'),
    # Parameterized routes after specific ones
    path('<int:pk>/', views.match_detail, name='match_detail'),
    path('<int:pk>/edit/', views.match_edit, name='match_edit'),
    path('<int:pk>/delete/', views.match_delete, name='match_delete'),
]

