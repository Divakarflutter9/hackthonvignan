from django.db import models
from django.contrib.auth.models import AbstractUser

class Donor(AbstractUser):
    profile_image = models.ImageField(upload_to='profiles/', null=True, blank=True)
    contact = models.CharField(max_length=15)
    blood_group = models.CharField(max_length=5, choices=[('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'), ('AB+', 'AB+'), ('AB-', 'AB-'), ('O+', 'O+'), ('O-', 'O-')])
    health_issues = models.BooleanField(default=False)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)

    def is_eligible(self):
        return not self.health_issues

class BloodRequest(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=15)
    blood_group = models.CharField(max_length=5, choices=[('A+', 'A+'), ('A-', 'A-'), ('B+', 'B+'), ('B-', 'B-'), ('AB+', 'AB+'), ('AB-', 'AB-'), ('O+', 'O+'), ('O-', 'O-')])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.blood_group}"