from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Donor, BloodRequest

class DonorRegistrationForm(UserCreationForm):
    class Meta:
        model = Donor
        fields = ['username', 'email', 'password1', 'password2', 'profile_image', 'contact', 'blood_group', 'health_issues', 'latitude', 'longitude']

class DonorLoginForm(AuthenticationForm):
    pass

class BloodRequestForm(forms.ModelForm):
    class Meta:
        model = BloodRequest
        fields = ['name', 'contact', 'blood_group']