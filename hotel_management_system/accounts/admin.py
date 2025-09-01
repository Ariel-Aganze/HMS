"""
Accounts admin configuration
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, Role, UserRole, RolePermission, UserSession

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """
    Custom user admin interface
    """
    list_display = ('username', 'email', 'first_name', 'last_name', 'user_type', 'department', 'is_active', 'date_joined')
    list_filter = ('user_type', 'department', 'is_active', 'is_staff', 'date_joined')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'employee_id')
    ordering = ('-date_joined',)
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal info'), {'fields': ('first_name', 'last_name', 'email', 'phone', 'avatar')}),
        (_('Employment'), {'fields': ('user_type', 'department', 'job_title', 'employee_id', 'hire_date', 'salary')}),
        (_('Preferences'), {'fields': ('preferred_language', 'theme_preference')}),
        (_('Permissions'), {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions'),
        }),
        (_('Important dates'), {'fields': ('last_login', 'date_joined')}),
    )
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('username', 'email', 'first_name', 'last_name', 'user_type', 'password1', 'password2'),
        }),
    )

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    """
    Admin interface for roles
    """
    list_display = ('name', 'department', 'parent_role', 'is_active', 'created_at')
    list_filter = ('department', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    ordering = ('department__name', 'name')

@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    """
    Admin interface for user role assignments
    """
    list_display = ('user', 'role', 'assigned_by', 'start_date', 'end_date', 'is_active')
    list_filter = ('role', 'is_active', 'created_at')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'role__name')
    ordering = ('-created_at',)

@admin.register(RolePermission)
class RolePermissionAdmin(admin.ModelAdmin):
    """
    Admin interface for role permissions
    """
    list_display = ('role', 'permission', 'granted_by', 'created_at')
    list_filter = ('role', 'permission__module', 'created_at')
    search_fields = ('role__name', 'permission__name')
    ordering = ('role__name', 'permission__module', 'permission__name')

# Register UserSession if you want to track it in admin
@admin.register(UserSession)
class UserSessionAdmin(admin.ModelAdmin):
    list_display = ('user', 'ip_address', 'login_time', 'last_activity', 'is_active')
    list_filter = ('is_active', 'login_time')
    readonly_fields = ('user', 'session_key', 'ip_address', 'user_agent', 'login_time', 'last_activity')
    ordering = ('-login_time',)