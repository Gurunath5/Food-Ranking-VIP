from django.urls import path
from . import views

urlpatterns = [
    path('receptionist/', views.receptionist, name='receptionist'),
    path('bill/', views.bill, name='billl'),
]
