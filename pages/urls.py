from django.urls import path, include
from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.about, name='home'),
    path('index/', views.index, name='index'),
    path('about/', views.about, name='about'),
]
