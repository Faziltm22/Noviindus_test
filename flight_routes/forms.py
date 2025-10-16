from django import forms
from .models import AirportRoute

class AirportRouteForm(forms.ModelForm):
    class Meta:
        model = AirportRoute
        fields = ['airport_code', 'connected_to', 'position', 'distance', 'duration']
        widgets = {
            'airport_code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Airport Code'}),
            'connected_to': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Connected Airport'}),
            'position': forms.Select(attrs={'class': 'form-select'}),
            'distance': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Distance (km)'}),
            'duration': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Duration (min)'}),
        }
