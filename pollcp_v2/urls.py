"""pollcp_v2 URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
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
from django.urls import path, re_path, include
from poll import views, models
from django.conf import settings
from django.views.generic import RedirectView
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views

urlpatterns = [

    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('search/', views.search, name='search'),
    path('search/', RedirectView.as_view(url='poll/', permanent=True)),
    path('vote/<poll_id>/', views.vote, name='vote'),
    path('vote/<poll_id>/', RedirectView.as_view(url='poll/', permanent=True)),
    path('message/', views.message, name='message'),
    path('message/', RedirectView.as_view(url='poll/', permanent=True)),
    path('results/<poll_id>/', views.results, name='results'),
    path('results/<poll_id>/', RedirectView.as_view(url='poll/', permanent=True)),
    path('feature/', views.feature, name='feature'),
    path('feature/', RedirectView.as_view(url='poll/', permanent=True)),

    path('register/', views.registerPage, name='register'),
    path('register/', RedirectView.as_view(url='poll/', permanent=True)),
    path('login/', views.loginPage, name='login'),
    path('login/', RedirectView.as_view(url='poll/', permanent=True)),
    path('logout/', views.logoutUser, name='logout'),
    path('logout/', RedirectView.as_view(url='poll/', permanent=True)),

    path('password_reset_form/', auth_views.PasswordResetView.as_view(template_name='poll/registration/password_reset_form.html'), name='password_reset_form'),
    path('password_reset_form/', RedirectView.as_view(url='poll/', permanent=True)),

    path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name='poll/registration/password_reset_done.html'), name='password_reset_done'),
    path('password_reset_done/', RedirectView.as_view(url='poll/', permanent=True)),

    path('password_reset_confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='poll/registration/password_reset_confirm.html'), name='password_reset_confirm'),
    path('password_reset_confirm/<uidb64>/<token>/', RedirectView.as_view(url='poll/', permanent=True)),

    path('password_reset_complete/', auth_views.PasswordResetCompleteView.as_view(template_name='poll/registration/password_reset_complete.html'), name='password_reset_complete'),
    path('password_reset_complete/', RedirectView.as_view(url='poll/', permanent=True)),

] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
