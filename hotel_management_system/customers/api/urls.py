from django.urls import path
from . import views

urlpatterns = [
    path('', views.CustomersListAPIView.as_view(), name='customer-list'),
    path('<int:pk>/', views.CustomersDetailAPIView.as_view(), name='customer-detail'),
]