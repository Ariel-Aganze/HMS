from django.shortcuts import render
from django.views.generic import View
from django.contrib.auth.mixins import LoginRequiredMixin

class StaffListView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Staff Management'})

class ScheduleView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Staff Schedule'})

class PayrollView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Payroll'})

class StaffDetailView(LoginRequiredMixin, View):
    def get(self, request, pk):
        return render(request, 'dashboard/coming_soon.html', {'title': 'Staff Details'})
