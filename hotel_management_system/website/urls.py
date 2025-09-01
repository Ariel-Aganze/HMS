"""
Website URLs (Public facing)
"""
from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('rooms/', views.RoomsView.as_view(), name='rooms'),
    path('services/', views.ServicesView.as_view(), name='services'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('book/', views.BookingView.as_view(), name='booking'),
    path('api/availability/', views.AvailabilityCheckView.as_view(), name='availability_check'),
]