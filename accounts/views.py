from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import SignupForm, LoginForm


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                login(request, user)
                messages.success(request, 'Account created successfully!')
                return redirect('home')
            except Exception as e:
                return render(request, 'accounts/signup.html', {'error': str(e)})
        else:
            return render(request, 'accounts/signup.html', {'form': form})
    
    return render(request, 'accounts/signup.html')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')
        
        try:
            user_profile = User.objects.get(first_name__iexact=name)
            user = authenticate(request, username=user_profile.username, password=password, backend='django.contrib.auth.backends.ModelBackend')
            if user is not None:
                login(request, user)
                messages.success(request, 'Welcome back!')
                return redirect('home')
            else:
                return render(request, 'accounts/login.html', {'error': 'Invalid credentials'})
        except User.DoesNotExist:
            return render(request, 'accounts/login.html', {'error': 'No account found with this name and phone'})
    
    return render(request, 'accounts/login.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')
