from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count
from .models import Team, Player
from .forms import TeamForm, PlayerForm


def is_admin(user):
    """Check if user is admin"""
    return user.is_authenticated and user.is_staff


@login_required
def team_list(request):
    """List all teams"""
    teams = Team.objects.annotate(player_count=Count('players')).order_by('name')
    context = {
        'teams': teams,
        'is_admin': request.user.is_staff,
    }
    return render(request, 'teams/team_list.html', context)


@login_required
@user_passes_test(is_admin)
def team_create(request):
    """Create a new team"""
    if request.method == 'POST':
        form = TeamForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Team created successfully!')
            return redirect('teams:team_list')
    else:
        form = TeamForm()
    return render(request, 'teams/team_form.html', {'form': form, 'action': 'Create'})


@login_required
@user_passes_test(is_admin)
def team_edit(request, pk):
    """Edit a team"""
    team = get_object_or_404(Team, pk=pk)
    if request.method == 'POST':
        form = TeamForm(request.POST, instance=team)
        if form.is_valid():
            form.save()
            messages.success(request, 'Team updated successfully!')
            return redirect('teams:team_list')
    else:
        form = TeamForm(instance=team)
    return render(request, 'teams/team_form.html', {'form': form, 'team': team, 'action': 'Edit'})


@login_required
@user_passes_test(is_admin)
def team_delete(request, pk):
    """Delete a team"""
    team = get_object_or_404(Team, pk=pk)
    if request.method == 'POST':
        team.delete()
        messages.success(request, 'Team deleted successfully!')
        return redirect('teams:team_list')
    return render(request, 'teams/team_confirm_delete.html', {'team': team})


@login_required
def player_list(request, team_pk=None):
    """List players, optionally filtered by team"""
    players = Player.objects.select_related('team')
    if team_pk:
        players = players.filter(team_id=team_pk)
    players = players.order_by('team', 'name')
    
    teams = Team.objects.all().order_by('name')
    context = {
        'players': players,
        'teams': teams,
        'selected_team': int(team_pk) if team_pk else None,
        'is_admin': request.user.is_staff,
    }
    return render(request, 'teams/player_list.html', context)


@login_required
@user_passes_test(is_admin)
def player_create(request):
    """Create a new player"""
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Player created successfully!')
            return redirect('teams:player_list')
    else:
        form = PlayerForm()
    return render(request, 'teams/player_form.html', {'form': form, 'action': 'Create'})


@login_required
@user_passes_test(is_admin)
def player_edit(request, pk):
    """Edit a player"""
    player = get_object_or_404(Player, pk=pk)
    if request.method == 'POST':
        form = PlayerForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            messages.success(request, 'Player updated successfully!')
            return redirect('teams:player_list')
    else:
        form = PlayerForm(instance=player)
    return render(request, 'teams/player_form.html', {'form': form, 'player': player, 'action': 'Edit'})


@login_required
@user_passes_test(is_admin)
def player_delete(request, pk):
    """Delete a player"""
    player = get_object_or_404(Player, pk=pk)
    if request.method == 'POST':
        player.delete()
        messages.success(request, 'Player deleted successfully!')
        return redirect('teams:player_list')
    return render(request, 'teams/player_confirm_delete.html', {'player': player})

