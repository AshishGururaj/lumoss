from django.contrib import admin
from .models import Match, PointsTable


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['fixture', 'team1_score', 'team2_score', 'result', 'created_at']
    list_filter = ['result', 'created_at']
    search_fields = ['fixture__team1__name', 'fixture__team2__name', 'man_of_the_match']
    autocomplete_fields = ['fixture']


@admin.register(PointsTable)
class PointsTableAdmin(admin.ModelAdmin):
    list_display = ['team', 'matches_played', 'matches_won', 'matches_lost', 'points', 'net_run_rate']
    list_filter = ['points']
    search_fields = ['team__name']
    readonly_fields = ['updated_at']

