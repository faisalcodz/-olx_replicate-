from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import UserProfile


class SignupForm(forms.Form):
    name = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=15)
    password = forms.CharField(widget=forms.PasswordInput)

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if UserProfile.objects.filter(phone=phone).exists():
            raise forms.ValidationError("Phone number already registered")
        return phone

    def save(self):
        data = self.cleaned_data
        user = User.objects.create_user(
            username=data['phone'],
            password=data['password'],
            first_name=data['name']
        )
        UserProfile.objects.create(
            user=user,
            phone=data['phone']
        )
        return user


class LoginForm(forms.Form):
    name = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=15)
    password = forms.CharField(widget=forms.PasswordInput)
