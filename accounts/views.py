from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages


def home(request):
    return render(request, 'index.html')


def register_view(request):
    return render(request, 'registration.html')


def dashboard(request):
    return render(request, 'dashboard.html')


def login_view(request):
    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            messages.success(request, "Login Successful!")
            return redirect('dashboard')

        else:
            messages.error(request, "Invalid Username or Password")

    return render(request, 'login.html')