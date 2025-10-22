from django.urls import path
from . import views

# app_name = 'basic_app'

urlpatterns = [
    path('', views.index, name='index'),          # Home page for app
    path('register/', views.register, name='register'),  # Registration page
    
    path('user_login/', views.user_login, name='user_login'),
]
