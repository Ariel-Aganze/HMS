from django.urls import path
from . import views

urlpatterns = [
    path('', views.ReservationsListAPIView.as_view(), name='reservation-list'),
    path('<int:pk>/', views.ReservationsDetailAPIView.as_view(), name='reservation-detail'),
    path('availability/', views.AvailabilityAPIView.as_view(), name='availability'),
]