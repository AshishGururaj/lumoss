from django import forms
from .models import Match
from fixtures.models import Fixture


class MatchForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ['fixture', 'team1_score', 'team1_wickets', 'team1_overs',
                  'team2_score', 'team2_wickets', 'team2_overs', 'result',
                  'man_of_the_match', 'notes']
        widgets = {
            'fixture': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'team1_score': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'required': True}),
            'team1_wickets': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 10}),
            'team1_overs': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 50, 'step': 0.1}),
            'team2_score': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'required': True}),
            'team2_wickets': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 10}),
            'team2_overs': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 50, 'step': 0.1}),
            'result': forms.Select(attrs={'class': 'form-control', 'required': True}),
            'man_of_the_match': forms.TextInput(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        fixture = kwargs.pop('fixture', None)
        super().__init__(*args, **kwargs)
        if fixture:
            self.fields['fixture'].initial = fixture
            self.fields['fixture'].queryset = Fixture.objects.filter(pk=fixture.pk)
        if self.instance and self.instance.pk:
            self.fields['fixture'].queryset = Fixture.objects.filter(pk=self.instance.fixture.pk)
    
    def clean_fixture(self):
        """Handle disabled fixture field"""
        if self.instance and self.instance.pk:
            return self.instance.fixture
        return self.cleaned_data.get('fixture')

