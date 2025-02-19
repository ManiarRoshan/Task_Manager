from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
from tasks.forms import CustomLoginForm

urlpatterns = [
    # Authentication URLs
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'), 
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add-task/', views.add_task, name='add_task'),
    path('', views.login, name='login'),
]