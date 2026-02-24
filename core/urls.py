from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # root URL → home page
    path('about/', views.about, name='about'),
]