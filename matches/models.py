from django.db import models
from django.core.validators import MinValueValidator
from fixtures.models import Fixture
from teams.models import Team


class Match(models.Model):
    """Match result model"""
    RESULT_CHOICES = [
        ('TEAM1_WIN', 'Team 1 Won'),
        ('TEAM2_WIN', 'Team 2 Won'),
        ('TIE', 'Tie'),
        ('NO_RESULT', 'No Result'),
    ]
    
    fixture = models.OneToOneField(Fixture, on_delete=models.CASCADE, related_name='match')
    team1_score = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    team1_wickets = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    team1_overs = models.DecimalField(max_digits=4, decimal_places=1, default=0.0)
    team2_score = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    team2_wickets = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    team2_overs = models.DecimalField(max_digits=4, decimal_places=1, default=0.0)
    result = models.CharField(max_length=20, choices=RESULT_CHOICES, blank=True)
    man_of_the_match = models.CharField(max_length=100, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['fixture']),
        ]
    
    def __str__(self):
        return f"Match: {self.fixture}"
    
    @property
    def winner(self):
        """Get the winning team"""
        if self.result == 'TEAM1_WIN':
            return self.fixture.team1
        elif self.result == 'TEAM2_WIN':
            return self.fixture.team2
        return None


class PointsTable(models.Model):
    """Points table entry for each team"""
    team = models.OneToOneField(Team, on_delete=models.CASCADE, related_name='points_entry')
    matches_played = models.IntegerField(default=0)
    matches_won = models.IntegerField(default=0)
    matches_lost = models.IntegerField(default=0)
    matches_tied = models.IntegerField(default=0)
    matches_no_result = models.IntegerField(default=0)
    points = models.IntegerField(default=0)
    net_run_rate = models.DecimalField(max_digits=6, decimal_places=3, default=0.000)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-points', '-net_run_rate']
        indexes = [
            models.Index(fields=['-points', '-net_run_rate']),
        ]
    
    def __str__(self):
        return f"{self.team.name} - {self.points} points"
    
    def calculate_points(self):
        """Calculate points based on matches"""
        # Typically: Win = 2 points, Tie/No Result = 1 point, Loss = 0 points
        self.points = (self.matches_won * 2) + (self.matches_tied * 1) + (self.matches_no_result * 1)
        return self.points

