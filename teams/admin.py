from django.contrib import admin
from .models import Team, Player


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ['name', 'short_name', 'created_at']
    search_fields = ['name', 'short_name']
    list_filter = ['created_at']


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ['name', 'team', 'role', 'jersey_number']
    list_filter = ['team', 'role']
    search_fields = ['name', 'team__name']
    autocomplete_fields = ['team']

