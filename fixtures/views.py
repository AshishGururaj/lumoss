from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from .models import Fixture
from .forms import FixtureForm
from teams.models import Team


def is_admin(user):
    """Check if user is admin"""
    return user.is_authenticated and user.is_staff


@login_required
def fixture_list(request):
    """List all fixtures"""
    fixtures = Fixture.objects.select_related('team1', 'team2').order_by('match_date')
    
    # Filter options
    status_filter = request.GET.get('status', '')
    if status_filter:
        fixtures = fixtures.filter(status=status_filter)
    
    context = {
        'fixtures': fixtures,
        'status_filter': status_filter,
        'is_admin': request.user.is_staff,
    }
    return render(request, 'fixtures/fixture_list.html', context)


@login_required
@user_passes_test(is_admin)
def fixture_create(request):
    """Create a new fixture"""
    if request.method == 'POST':
        form = FixtureForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fixture created successfully!')
            return redirect('fixtures:fixture_list')
    else:
        form = FixtureForm()
    return render(request, 'fixtures/fixture_form.html', {'form': form, 'action': 'Create'})


@login_required
@user_passes_test(is_admin)
def fixture_edit(request, pk):
    """Edit a fixture"""
    fixture = get_object_or_404(Fixture, pk=pk)
    if request.method == 'POST':
        form = FixtureForm(request.POST, instance=fixture)
        if form.is_valid():
            form.save()
            messages.success(request, 'Fixture updated successfully!')
            return redirect('fixtures:fixture_list')
    else:
        form = FixtureForm(instance=fixture)
    return render(request, 'fixtures/fixture_form.html', {'form': form, 'fixture': fixture, 'action': 'Edit'})


@login_required
@user_passes_test(is_admin)
def fixture_delete(request, pk):
    """Delete a fixture"""
    fixture = get_object_or_404(Fixture, pk=pk)
    if request.method == 'POST':
        fixture.delete()
        messages.success(request, 'Fixture deleted successfully!')
        return redirect('fixtures:fixture_list')
    return render(request, 'fixtures/fixture_confirm_delete.html', {'fixture': fixture})


@login_required
@user_passes_test(is_admin)
def fixture_auto_generate(request):
    """Auto-generate fixtures for all teams"""
    if request.method == 'POST':
        teams = list(Team.objects.all())
        if len(teams) < 2:
            messages.error(request, 'At least 2 teams are required to generate fixtures.')
            return redirect('fixtures:fixture_list')
        
        # Generate round-robin fixtures
        fixtures_created = 0
        for i in range(len(teams)):
            for j in range(i + 1, len(teams)):
                # Check if fixture already exists
                if not Fixture.objects.filter(
                    Q(team1=teams[i], team2=teams[j]) | Q(team1=teams[j], team2=teams[i])
                ).exists():
                    Fixture.objects.create(
                        team1=teams[i],
                        team2=teams[j],
                        match_date=timezone.now(),
                        status='SCHEDULED'
                    )
                    fixtures_created += 1
        
        messages.success(request, f'Successfully generated {fixtures_created} fixtures!')
        return redirect('fixtures:fixture_list')
    
    return redirect('fixtures:fixture_list')

