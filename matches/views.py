from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q, F, Case, When, IntegerField
from django.db import transaction
from .models import Match, PointsTable
from .forms import MatchForm
from fixtures.models import Fixture
from teams.models import Team


def is_admin(user):
    """Check if user is admin"""
    return user.is_authenticated and user.is_staff


@login_required
def match_list(request):
    """List all matches"""
    matches = Match.objects.select_related('fixture__team1', 'fixture__team2').order_by('-created_at')
    
    # Filter options
    status_filter = request.GET.get('status', '')
    if status_filter:
        matches = matches.filter(fixture__status=status_filter)
    
    context = {
        'matches': matches,
        'status_filter': status_filter,
        'is_admin': request.user.is_staff,
    }
    return render(request, 'matches/match_list.html', context)


@login_required
def match_detail(request, pk):
    """View match details"""
    match = get_object_or_404(Match.objects.select_related('fixture__team1', 'fixture__team2'), pk=pk)
    context = {
        'match': match,
        'is_admin': request.user.is_staff,
    }
    return render(request, 'matches/match_detail.html', context)


@login_required
@user_passes_test(is_admin)
def match_create(request, fixture_pk=None):
    """Create a new match result"""
    fixture = None
    if fixture_pk:
        fixture = get_object_or_404(Fixture, pk=fixture_pk)
        # Check if match already exists
        if hasattr(fixture, 'match'):
            messages.warning(request, 'Match result already exists for this fixture.')
            return redirect('matches:match_edit', pk=fixture.match.pk)
    
    if request.method == 'POST':
        form = MatchForm(request.POST, fixture=fixture)
        if form.is_valid():
            match = form.save(commit=False)
            if fixture:
                match.fixture = fixture
            match.save()
            # Update fixture status
            match.fixture.status = 'COMPLETED'
            match.fixture.save()
            # Update points table
            update_points_table(match)
            messages.success(request, 'Match result saved successfully!')
            return redirect('matches:match_detail', pk=match.pk)
    else:
        form = MatchForm(fixture=fixture)
    
    context = {
        'form': form,
        'fixture': fixture,
        'action': 'Create',
    }
    return render(request, 'matches/match_form.html', context)


@login_required
@user_passes_test(is_admin)
def match_edit(request, pk):
    """Edit a match result"""
    match = get_object_or_404(Match, pk=pk)
    if request.method == 'POST':
        form = MatchForm(request.POST, instance=match)
        if form.is_valid():
            match = form.save()
            # Recalculate points table from scratch to handle edits correctly
            recalculate_points_table()
            messages.success(request, 'Match result updated successfully!')
            return redirect('matches:match_detail', pk=match.pk)
    else:
        form = MatchForm(instance=match)
    
    context = {
        'form': form,
        'match': match,
        'action': 'Edit',
    }
    return render(request, 'matches/match_form.html', context)


@login_required
@user_passes_test(is_admin)
def match_delete(request, pk):
    """Delete a match result"""
    match = get_object_or_404(Match, pk=pk)
    if request.method == 'POST':
        fixture = match.fixture
        match.delete()
        # Reset fixture status
        fixture.status = 'SCHEDULED'
        fixture.save()
        # Recalculate points table
        recalculate_points_table()
        messages.success(request, 'Match result deleted successfully!')
        return redirect('matches:match_list')
    return render(request, 'matches/match_confirm_delete.html', {'match': match})


def update_points_table(match):
    """Update points table after match result"""
    fixture = match.fixture
    team1 = fixture.team1
    team2 = fixture.team2
    
    # Get or create points table entries
    pt1, _ = PointsTable.objects.get_or_create(team=team1)
    pt2, _ = PointsTable.objects.get_or_create(team=team2)
    
    # Update matches played
    pt1.matches_played += 1
    pt2.matches_played += 1
    
    # Update based on result
    if match.result == 'TEAM1_WIN':
        pt1.matches_won += 1
        pt2.matches_lost += 1
    elif match.result == 'TEAM2_WIN':
        pt2.matches_won += 1
        pt1.matches_lost += 1
    elif match.result == 'TIE':
        pt1.matches_tied += 1
        pt2.matches_tied += 1
    elif match.result == 'NO_RESULT':
        pt1.matches_no_result += 1
        pt2.matches_no_result += 1
    
    # Calculate net run rate (simplified - average of all matches)
    if match.team1_overs > 0 and match.team2_overs > 0:
        team1_rr = match.team1_score / float(match.team1_overs)
        team2_rr = match.team2_score / float(match.team2_overs)
        nrr_diff = team1_rr - team2_rr
        if pt1.matches_played == 1:
            pt1.net_run_rate = nrr_diff
        else:
            pt1.net_run_rate = (pt1.net_run_rate * (pt1.matches_played - 1) + nrr_diff) / pt1.matches_played
        
        if pt2.matches_played == 1:
            pt2.net_run_rate = -nrr_diff
        else:
            pt2.net_run_rate = (pt2.net_run_rate * (pt2.matches_played - 1) - nrr_diff) / pt2.matches_played
    
    # Recalculate points
    pt1.calculate_points()
    pt2.calculate_points()
    
    pt1.save()
    pt2.save()


def recalculate_points_table():
    """Recalculate entire points table from all matches"""
    # Reset all points
    PointsTable.objects.all().update(
        matches_played=0,
        matches_won=0,
        matches_lost=0,
        matches_tied=0,
        matches_no_result=0,
        points=0,
        net_run_rate=0.000
    )
    
    # Recalculate from all matches
    matches = Match.objects.select_related('fixture__team1', 'fixture__team2').all()
    for match in matches:
        update_points_table(match)


@login_required
def points_table(request):
    """Display live points table"""
    points = PointsTable.objects.select_related('team').order_by('-points', '-net_run_rate')
    context = {
        'points_table': points,
        'is_admin': request.user.is_staff,
    }
    return render(request, 'matches/points_table.html', context)

