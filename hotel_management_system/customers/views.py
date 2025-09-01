from django.shortcuts import render
from django.views.generic import View
from django.contrib.auth.mixins import LoginRequiredMixin

class CustomerListView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Customers'})

class CustomerCreateView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Add Customer'})

class CustomerDetailView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Customer Details'})

class CustomerUpdateView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Edit Customer'})
