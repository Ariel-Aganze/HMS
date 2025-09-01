from django.urls import path
from . import views

urlpatterns = [
    path('', views.PaymentsListAPIView.as_view(), name='payment-list'),
    path('initiate/', views.InitiatePaymentAPIView.as_view(), name='initiate-payment'),
    path('verify/', views.VerifyPaymentAPIView.as_view(), name='verify-payment'),
]