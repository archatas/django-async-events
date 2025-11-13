from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from .models import UserActivity


def login_view(request):
    demo_type = request.GET.get('demo', 'websocket')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        demo_type = request.POST.get('demo_type', 'websocket')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
        else:
            user = User.objects.filter(username=username).first()
            if not user:
                user = User.objects.create_user(username=username, password=password)
                login(request, user)
        
        if demo_type == 'sse':
            return redirect('sse_vanilla')
        else:
            return redirect('websocket_vanilla')
    
    return render(request, 'accounts/login.html', {'demo_type': demo_type})


@login_required
def logout_view(request):
    demo_type = request.GET.get('demo', 'websocket')
    logout(request)
    return redirect(f'/accounts/login/?demo={demo_type}')


@login_required
def get_active_users_api(request):
    active_users = UserActivity.get_recent_users()
    return JsonResponse({'users': active_users})

