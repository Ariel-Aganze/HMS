from django.urls import path
from . import views

app_name = 'staff'

urlpatterns = [
    path('', views.StaffListView.as_view(), name='list'),
    path('schedule/', views.ScheduleView.as_view(), name='schedule'),
    path('payroll/', views.PayrollView.as_view(), name='payroll'),
    path('<int:pk>/', views.StaffDetailView.as_view(), name='detail'),
]