from django import forms
from .models import TiffinItem

class TiffinItemForm(forms.ModelForm):
    class Meta:
        model = TiffinItem
        fields = ['name', 'description', 'category', 'price', 'available']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'category': forms.TextInput(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'available': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
