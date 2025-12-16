from django.contrib import admin
from .models import Fixture


@admin.register(Fixture)
class FixtureAdmin(admin.ModelAdmin):
    list_display = ['team1', 'team2', 'match_date', 'venue', 'status']
    list_filter = ['status', 'match_date']
    search_fields = ['team1__name', 'team2__name', 'venue']
    autocomplete_fields = ['team1', 'team2']
    date_hierarchy = 'match_date'

