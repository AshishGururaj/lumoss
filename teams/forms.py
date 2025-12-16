from django import forms
from .models import Team, Player


class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['name', 'short_name', 'logo']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'short_name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'logo': forms.URLInput(attrs={'class': 'form-control'}),
        }


class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['name', 'team', 'role', 'jersey_number']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'required': True}),
            'team': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'role': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'jersey_number': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'max': 99}),
        }

