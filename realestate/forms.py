from django import forms
from .models import RealEstate


class RealEstateForm(forms.ModelForm):
    class Meta:
        model = RealEstate
        fields = ['title', 'description', 'property_type', 'condition', 'price',
                  'area', 'bedrooms', 'bathrooms', 'image', 'location', 'contact_number']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(attrs={'min': 0}),
            'area': forms.NumberInput(attrs={'min': 0}),
            'bedrooms': forms.NumberInput(attrs={'min': 0}),
            'bathrooms': forms.NumberInput(attrs={'min': 0}),
        }
