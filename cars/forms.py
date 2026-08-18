from django import forms
from .models import Car


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ['title', 'description', 'make', 'model_name', 'year', 'price',
                  'category', 'condition', 'mileage', 'image', 'location', 'contact_number']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'year': forms.NumberInput(attrs={'min': 1900, 'max': 2026}),
            'price': forms.NumberInput(attrs={'min': 0}),
            'mileage': forms.NumberInput(attrs={'min': 0}),
        }
