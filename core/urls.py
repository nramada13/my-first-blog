from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('time/', views.current_time, name='current_time'),
]
