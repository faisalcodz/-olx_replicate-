from django import forms
from .models import Phone


class PhoneForm(forms.ModelForm):
    class Meta:
        model = Phone
        fields = ['title', 'description', 'brand', 'model_name', 'storage', 'condition',
                  'price', 'image', 'location', 'contact_number']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'price': forms.NumberInput(attrs={'min': 0}),
        }
