from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from .forms import DonorRegistrationForm, DonorLoginForm, BloodRequestForm
from .models import BloodRequest, Donor
import json

def home(request):
    recent_requests = BloodRequest.objects.order_by('-created_at')[:5]
    return render(request, 'home.html', {'recent_requests': recent_requests})

def about(request):
    return render(request, 'about.html')

def donors(request):
    eligible_donors = Donor.objects.filter(health_issues=False)
    donors_json = json.dumps([{
        'name': d.username,
        'contact': d.contact,
        'blood_group': d.blood_group,
        'lat': d.latitude,
        'lng': d.longitude
    } for d in eligible_donors if d.latitude and d.longitude])
    return render(request, 'donors.html', {'donors': eligible_donors, 'donors_json': donors_json})

def register(request):
    if request.method == 'POST':
        form = DonorRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            if user.is_eligible():
                pass  # Eligible logic (already handled by model)
            login(request, user)
            return redirect('home')
    else:
        form = DonorRegistrationForm()
    return render(request, 'register.html', {'form': form})

def user_login(request):
    if request.method == 'POST':
        form = DonorLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = DonorLoginForm()
    return render(request, 'login.html', {'form': form})

def need_blood(request):
    donors = Donor.objects.filter(health_issues=False)
    donors_json = json.dumps([{
        'name': d.username,
        'contact': d.contact,
        'blood_group': d.blood_group,
        'lat': d.latitude,
        'lng': d.longitude
    } for d in donors if d.latitude and d.longitude])
    if request.method == 'POST':
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'need_blood.html', {'form': form, 'donors_json': donors_json, 'donors': donors})
    else:
        form = BloodRequestForm()
    return render(request, 'need_blood.html', {'form': form, 'donors_json': donors_json, 'donors': donors})