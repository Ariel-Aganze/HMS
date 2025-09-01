"""
Core admin configuration
"""
from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import HotelConfiguration, Department, Permission, ActivityLog, Notification

@admin.register(HotelConfiguration)
class HotelConfigurationAdmin(admin.ModelAdmin):
    """
    Admin interface for hotel configuration
    """
    list_display = ('name', 'email', 'phone', 'default_currency', 'created_at')
    fieldsets = (
        (_('Basic Information'), {
            'fields': ('name', 'address', 'phone', 'email', 'website')
        }),
        (_('Business Settings'), {
            'fields': ('default_currency', 'timezone', 'check_in_time', 'check_out_time')
        }),
        (_('Policies'), {
            'fields': ('allow_overbooking', 'overbooking_percentage', 'deposit_percentage', 'cancellation_hours')
        }),
        (_('Appearance'), {
            'fields': ('primary_color', 'logo', 'favicon')
        }),
        (_('Advanced'), {
            'fields': ('enabled_modules', 'business_rules'),
            'classes': ('collapse',)
        })
    )
    
    def has_add_permission(self, request):
        # Only allow one hotel configuration
        return not HotelConfiguration.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        # Don't allow deletion of hotel configuration
        return False

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    """
    Admin interface for departments
    """
    list_display = ('name', 'description', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('name',)

@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    """
    Admin interface for permissions
    """
    list_display = ('name', 'module', 'action', 'codename')
    list_filter = ('module', 'action')
    search_fields = ('name', 'codename', 'description')
    ordering = ('module', 'action', 'name')

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    """
    Admin interface for activity logs
    """
    list_display = ('user', 'action', 'model_name', 'object_repr', 'timestamp')
    list_filter = ('action', 'model_name', 'timestamp')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'object_repr')
    readonly_fields = ('user', 'action', 'model_name', 'object_id', 'object_repr', 'changes', 'ip_address', 'user_agent', 'timestamp')
    ordering = ('-timestamp',)
    
    def has_add_permission(self, request):
        return False
    
    def has_change_permission(self, request, obj=None):
        return False

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    """
    Admin interface for notifications
    """
    list_display = ('title', 'recipient', 'notification_type', 'is_read', 'created_at')
    list_filter = ('notification_type', 'is_read', 'created_at')
    search_fields = ('title', 'message', 'recipient__username')
    ordering = ('-created_at',)