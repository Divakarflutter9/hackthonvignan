from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('donors/', views.donors, name='donors'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('need_blood/', views.need_blood, name='need_blood'),
]