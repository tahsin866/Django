"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from .views import users_api, SigninView, admin_dashboard_api, madrasa_dashboard_api

urlpatterns = [
    path('api/users/', users_api),
    path('auth/signin', SigninView.as_view()),
    path('api/admin/dashboard/', admin_dashboard_api),
    path('api/madrasa/dashboard/', madrasa_dashboard_api),
]
