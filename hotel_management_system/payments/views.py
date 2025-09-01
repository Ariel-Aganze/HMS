from django.shortcuts import render
from django.views.generic import View
from django.contrib.auth.mixins import LoginRequiredMixin

class PaymentListView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Payments'})

class ProcessPaymentView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Process Payment'})

class PaymentCallbackView(View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Payment Callback'})

class PaymentDetailView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Payment Details'})
