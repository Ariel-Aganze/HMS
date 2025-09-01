from django.urls import path
from . import views

urlpatterns = [
    path('', views.StaffListAPIView.as_view(), name='staff-list'),
    path('<int:pk>/', views.StaffDetailAPIView.as_view(), name='staff-detail'),
    path('schedule/', views.ScheduleAPIView.as_view(), name='schedule'),
]