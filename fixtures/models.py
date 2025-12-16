from django.db import models
from django.core.validators import MinValueValidator
from teams.models import Team


class Fixture(models.Model):
    """Fixture model for tournament matches"""
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('LIVE', 'Live'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    
    team1 = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='fixtures_as_team1')
    team2 = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='fixtures_as_team2')
    match_date = models.DateTimeField()
    venue = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='SCHEDULED')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['match_date']
        indexes = [
            models.Index(fields=['match_date']),
            models.Index(fields=['status']),
        ]
    
    def __str__(self):
        return f"{self.team1.short_name} vs {self.team2.short_name} - {self.match_date.strftime('%Y-%m-%d')}"
    
    def clean(self):
        from django.core.exceptions import ValidationError
        if self.team1_id and self.team2_id and self.team1_id == self.team2_id:
            raise ValidationError('Team 1 and Team 2 cannot be the same.')
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

