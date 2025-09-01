"""
Core views for dashboard
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import View, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.utils.translation import gettext as _
from django.db.models import Count, Sum
from django.utils import timezone
from django.http import JsonResponse
from datetime import datetime, timedelta
from .models import HotelConfiguration, Notification, ActivityLog

class DashboardView(LoginRequiredMixin, View):
    """
    Main dashboard view with statistics and overview
    """
    template_name = 'dashboard/dashboard.html'
    
    def get(self, request):
        # Basic statistics for now - we'll enhance this when other modules are ready
        stats = {
            'total_rooms': 0,  # Will be populated when rooms app is ready
            'occupied_rooms': 0,
            'available_rooms': 0,
            'total_reservations': 0,
            'todays_checkins': 0,
            'todays_checkouts': 0,
            'total_customers': 0,
            'recent_customers': 0,
            'occupancy_rate': 0,
        }
        
        # Try to get real data if models exist
        try:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            stats['total_customers'] = User.objects.filter(user_type='customer').count()
        except Exception:
            pass
        
        # Recent activities
        recent_activities = ActivityLog.objects.select_related(
            'user'
        ).order_by('-timestamp')[:10]
        
        # Unread notifications
        notifications = request.user.notifications.filter(
            is_read=False
        ).order_by('-created_at')[:5] if hasattr(request.user, 'notifications') else []
        
        context = {
            'stats': stats,
            'recent_reservations': [],  # Will be populated when reservations app is ready
            'recent_activities': recent_activities,
            'notifications': notifications,
        }
        
        return render(request, self.template_name, context)

class SettingsView(LoginRequiredMixin, View):
    """
    Hotel settings configuration
    """
    template_name = 'dashboard/settings.html'
    
    def get(self, request):
        config = HotelConfiguration.get_config()
        context = {
            'config': config,
        }
        return render(request, self.template_name, context)
    
    def post(self, request):
        config = HotelConfiguration.get_config()
        
        # Update basic information
        config.name = request.POST.get('name', config.name)
        config.address = request.POST.get('address', config.address)
        config.phone = request.POST.get('phone', config.phone)
        config.email = request.POST.get('email', config.email)
        config.website = request.POST.get('website', config.website)
        
        # Update business settings
        config.default_currency = request.POST.get('default_currency', config.default_currency)
        config.timezone = request.POST.get('timezone', config.timezone)
        config.deposit_percentage = request.POST.get('deposit_percentage', config.deposit_percentage)
        config.cancellation_hours = request.POST.get('cancellation_hours', config.cancellation_hours)
        
        # Update appearance
        config.primary_color = request.POST.get('primary_color', config.primary_color)
        
        # Handle file uploads
        if request.FILES.get('logo'):
            config.logo = request.FILES['logo']
        if request.FILES.get('favicon'):
            config.favicon = request.FILES['favicon']
        
        config.save()
        
        messages.success(request, _('Settings updated successfully!'))
        return redirect('core:settings')

class NotificationListView(LoginRequiredMixin, ListView):
    """
    List all notifications for the current user
    """
    model = Notification
    template_name = 'dashboard/notifications.html'
    context_object_name = 'notifications'
    paginate_by = 20
    
    def get_queryset(self):
        return self.request.user.notifications.all().order_by('-created_at')

class MarkNotificationReadView(LoginRequiredMixin, View):
    """
    Mark a notification as read
    """
    def post(self, request, pk):
        notification = get_object_or_404(
            Notification, 
            pk=pk, 
            recipient=request.user
        )
        notification.is_read = True
        notification.save()
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success'})
        
        return redirect('core:notifications')

class ActivityLogListView(LoginRequiredMixin, ListView):
    """
    List activity logs
    """
    model = ActivityLog
    template_name = 'dashboard/activity_logs.html'
    context_object_name = 'activities'
    paginate_by = 50
    
    def get_queryset(self):
        return ActivityLog.objects.all().order_by('-timestamp')