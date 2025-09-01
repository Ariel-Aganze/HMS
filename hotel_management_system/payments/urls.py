from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('', views.PaymentListView.as_view(), name='list'),
    path('process/', views.ProcessPaymentView.as_view(), name='process'),
    path('callback/', views.PaymentCallbackView.as_view(), name='callback'),
    path('<int:pk>/', views.PaymentDetailView.as_view(), name='detail'),
]