from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
import random
from django.http import JsonResponse

from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from django.contrib.auth import authenticate
from django.contrib.auth.models import User   # ⬅️ ОЦЕ ВАЖЛИВО

from .models import Profile, Swipe, Message
from rest_framework.decorators import throttle_classes
from .throttles import (
    LoginRateThrottle, RegisterRateThrottle,
    SwipeRateThrottle, ProfilesRateThrottle, MessageRateThrottle
)


def logout_view(request):
    logout(request)
    return redirect('/login/')


def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('/')
        else:
            return render(request, 'core/login.html', {
                'error': 'Невірний логін або пароль'
            })

    return render(request, 'core/login.html')


def register_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'core/register.html', {
                'error': 'Користувач вже існує'
            })

        user = User.objects.create_user(username=username, password=password)
        Profile.objects.create(user=user)

        login(request, user)  # автологін після реєстрації
        return redirect('/')

    return render(request, 'core/register.html')

@login_required
def edit_profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        profile.age = request.POST.get('age') or None
        profile.location = request.POST.get('location', '')
        profile.bio = request.POST.get('bio', '')
        profile.save()
        return redirect('/')

    return render(request, 'core/edit_profile.html', {'profile': profile})


@login_required(login_url='/login/')
def home_page(request):
    return render(request, 'core/home.html')

@csrf_exempt
@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
@throttle_classes([RegisterRateThrottle])
def register_view(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if User.objects.filter(username=username).exists():
        return Response({"error": "User exists"}, status=400)

    user = User.objects.create_user(username=username, password=password)
    Profile.objects.create(user=user)
    return Response({"message": "registered"})

@csrf_exempt
@api_view(['POST'])
@authentication_classes([])
@permission_classes([AllowAny])
@throttle_classes([LoginRateThrottle])
def login_view(request):
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)
    if not user:
        return Response({"error": "Invalid credentials"}, status=401)

    return Response({"message": "login success"})

@csrf_exempt
@api_view(['GET'])
@login_required
def profiles_view(request):
    qs = Profile.objects.exclude(user=request.user)
    if not qs.exists():
        return Response({"message": "No profiles"}, status=404)

    profile = random.choice(list(qs))
    return Response({
        "id": profile.user.id,
        "username": profile.user.username,
        "age": profile.age,
        "location": profile.location,
        "bio": profile.bio,
    })

@api_view(['POST'])
@login_required
def swipe_view(request):
    to_id = request.data.get('to_user')
    liked = request.data.get('liked', True)

    to_user = User.objects.get(id=to_id)

    Swipe.objects.update_or_create(
        from_user=request.user,   # ⬅️ ВАЖЛИВО
        to_user=to_user,
        defaults={'liked': liked}
    )

    return Response({"message": "liked"})


@api_view(['GET'])
@login_required
def liked_users_view(request):
    likes = Swipe.objects.filter(from_user=request.user, liked=True)\
        .select_related('to_user')

    data = [
        {
            "id": s.to_user.id,
            "username": s.to_user.username
        }
        for s in likes
    ]
    return Response(data)
