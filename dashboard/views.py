from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Q
from teams.models import Team, Player
from fixtures.models import Fixture
from matches.models import Match, PointsTable


def login_view(request):
    """User login view"""
    if request.user.is_authenticated:
        return redirect('dashboard:home')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard:home')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'dashboard/login.html')


@login_required
def home(request):
    """Home dashboard - different for admin and viewer"""
    is_admin = request.user.is_staff
    
    # Get statistics
    total_teams = Team.objects.count()
    total_players = Player.objects.count()
    total_fixtures = Fixture.objects.count()
    completed_matches = Match.objects.count()
    upcoming_fixtures = Fixture.objects.filter(status='SCHEDULED').count()
    
    # Recent matches
    recent_matches = Match.objects.select_related('fixture__team1', 'fixture__team2').order_by('-created_at')[:5]
    
    # Top teams by points
    top_teams = PointsTable.objects.select_related('team').order_by('-points', '-net_run_rate')[:5]
    
    context = {
        'is_admin': is_admin,
        'total_teams': total_teams,
        'total_players': total_players,
        'total_fixtures': total_fixtures,
        'completed_matches': completed_matches,
        'upcoming_fixtures': upcoming_fixtures,
        'recent_matches': recent_matches,
        'top_teams': top_teams,
    }
    
    if is_admin:
        return render(request, 'dashboard/admin_dashboard.html', context)
    else:
        return render(request, 'dashboard/viewer_dashboard.html', context)


@login_required
def match_viewer(request):
    """Match viewer for all matches"""
    matches = Match.objects.select_related('fixture__team1', 'fixture__team2').order_by('-created_at')
    
    # Filter options
    status_filter = request.GET.get('status', '')
    if status_filter:
        matches = matches.filter(fixture__status=status_filter)
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        matches = matches.filter(
            Q(fixture__team1__name__icontains=search_query) |
            Q(fixture__team2__name__icontains=search_query)
        )
    
    context = {
        'matches': matches,
        'status_filter': status_filter,
        'search_query': search_query,
        'is_admin': request.user.is_staff,
    }
    return render(request, 'dashboard/match_viewer.html', context)

