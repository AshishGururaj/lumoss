from django import forms
from .models import Fixture


class FixtureForm(forms.ModelForm):
    class Meta:
        model = Fixture
        fields = ['team1', 'team2', 'match_date', 'venue', 'status']
        widgets = {
            'team1': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'team2': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'match_date': forms.DateTimeInput(attrs={'class': 'form-control', 'type': 'datetime-local', 'required': True}),
            'venue': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control', 'required': True}),
        }

