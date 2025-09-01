from django.urls import path
from . import views

app_name = 'reservations'

urlpatterns = [
    path('', views.ReservationListView.as_view(), name='list'),
    path('create/', views.ReservationCreateView.as_view(), name='create'),
    path('calendar/', views.CalendarView.as_view(), name='calendar'),
    path('<int:pk>/', views.ReservationDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.ReservationUpdateView.as_view(), name='edit'),
    path('<int:pk>/checkin/', views.CheckInView.as_view(), name='checkin'),
    path('<int:pk>/checkout/', views.CheckOutView.as_view(), name='checkout'),
]