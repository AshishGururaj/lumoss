from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Team(models.Model):
    """Team model for cricket tournament"""
    name = models.CharField(max_length=100, unique=True)
    short_name = models.CharField(max_length=10, unique=True)
    logo = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
        indexes = [
            models.Index(fields=['name']),
        ]
    
    def __str__(self):
        return self.name


class Player(models.Model):
    """Player model"""
    ROLE_CHOICES = [
        ('BAT', 'Batsman'),
        ('BOWL', 'Bowler'),
        ('AR', 'All-Rounder'),
        ('WK', 'Wicket-Keeper'),
    ]
    
    name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')
    role = models.CharField(max_length=4, choices=ROLE_CHOICES, default='BAT')
    jersey_number = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(99)],
        null=True, blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['team', 'name']
        unique_together = [['team', 'jersey_number']]
        indexes = [
            models.Index(fields=['team', 'name']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.team.short_name})"

