"""
Setup script for Cricket Event Organizer Platform
Run this after initial setup to create sample data (optional)
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cricket_platform.settings')
django.setup()

from teams.models import Team, Player
from fixtures.models import Fixture
from django.utils import timezone
from datetime import timedelta

def create_sample_data():
    """Create sample teams and players for testing"""
    print("Creating sample data...")
    
    # Create teams
    teams_data = [
        {'name': 'Mumbai Indians', 'short_name': 'MI'},
        {'name': 'Chennai Super Kings', 'short_name': 'CSK'},
        {'name': 'Royal Challengers Bangalore', 'short_name': 'RCB'},
        {'name': 'Kolkata Knight Riders', 'short_name': 'KKR'},
    ]
    
    teams = []
    for team_data in teams_data:
        team, created = Team.objects.get_or_create(
            short_name=team_data['short_name'],
            defaults={'name': team_data['name']}
        )
        teams.append(team)
        if created:
            print(f"Created team: {team.name}")
    
    # Create sample players
    roles = ['BAT', 'BOWL', 'AR', 'WK']
    for team in teams:
        for i in range(5):
            player, created = Player.objects.get_or_create(
                name=f"Player {i+1} {team.short_name}",
                team=team,
                defaults={
                    'role': roles[i % len(roles)],
                    'jersey_number': i + 1
                }
            )
            if created:
                print(f"Created player: {player.name}")
    
    print("\nSample data created successfully!")
    print(f"Created {len(teams)} teams with players.")
    print("\nYou can now:")
    print("1. Login to the admin panel to manage data")
    print("2. Create fixtures and log match results")
    print("3. View the points table as matches are completed")

if __name__ == '__main__':
    create_sample_data()

