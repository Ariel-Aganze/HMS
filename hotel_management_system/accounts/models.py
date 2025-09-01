"""
Custom user models for HMS
"""
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _
from core.models import TimeStampedModel, Department, Permission

class User(AbstractUser):
    """
    Custom user model extending Django's AbstractUser
    """
    USER_TYPE_CHOICES = [
        ('admin', _('Administrator')),
        ('manager', _('Manager')),
        ('staff', _('Staff Member')),
        ('customer', _('Customer')),
    ]
    
    # Basic Information
    user_type = models.CharField(_('User Type'), max_length=20, choices=USER_TYPE_CHOICES, default='staff')
    phone = models.CharField(_('Phone Number'), max_length=15, blank=True)
    avatar = models.ImageField(_('Avatar'), upload_to='avatars/', blank=True, null=True)
    
    # Employment Information (for staff)
    employee_id = models.CharField(_('Employee ID'), max_length=20, blank=True, unique=True, null=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    job_title = models.CharField(_('Job Title'), max_length=100, blank=True)
    hire_date = models.DateField(_('Hire Date'), null=True, blank=True)
    salary = models.DecimalField(_('Salary'), max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Preferences
    preferred_language = models.CharField(
        _('Preferred Language'),
        max_length=5,
        choices=[('en', 'English'), ('fr', 'French'), ('sw', 'Swahili')],
        default='en'
    )
    theme_preference = models.CharField(
        _('Theme Preference'),
        max_length=10,
        choices=[('light', 'Light'), ('dark', 'Dark'), ('system', 'System')],
        default='system'
    )
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    created_at = models.DateTimeField(_('Created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated at'), auto_now=True)
    
    class Meta:
        verbose_name = _('User')
        verbose_name_plural = _('Users')
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.username})"
    
    def get_full_name(self):
        """Return the full name of the user"""
        return f"{self.first_name} {self.last_name}".strip() or self.username
    
    @property
    def is_admin(self):
        return self.user_type == 'admin' or self.is_superuser
    
    @property
    def is_manager(self):
        return self.user_type in ['admin', 'manager'] or self.is_superuser
    
    @property
    def is_staff_member(self):
        return self.user_type in ['admin', 'manager', 'staff'] or self.is_superuser

class Role(TimeStampedModel):
    """
    Custom roles for flexible permission management
    """
    name = models.CharField(_('Role Name'), max_length=100)
    description = models.TextField(_('Description'), blank=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, null=True, blank=True)
    is_active = models.BooleanField(_('Is Active'), default=True)
    
    # Hierarchical roles
    parent_role = models.ForeignKey('self', null=True, blank=True, on_delete=models.CASCADE)
    
    class Meta:
        verbose_name = _('Role')
        verbose_name_plural = _('Roles')
        unique_together = ('name', 'department')
    
    def __str__(self):
        if self.department:
            return f"{self.department.name} - {self.name}"
        return self.name

class UserRole(TimeStampedModel):
    """
    User role assignment with time-based permissions
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    assigned_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='role_assignments_made')
    
    # Time-based permissions
    start_date = models.DateField(_('Start Date'), null=True, blank=True)
    end_date = models.DateField(_('End Date'), null=True, blank=True)
    is_active = models.BooleanField(_('Is Active'), default=True)
    
    class Meta:
        verbose_name = _('User Role')
        verbose_name_plural = _('User Roles')
        unique_together = ('user', 'role')
    
    def __str__(self):
        return f"{self.user} - {self.role}"

class RolePermission(TimeStampedModel):
    """
    Role permission assignment
    """
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='permissions')
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    granted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    
    # Advanced permission controls
    conditions = models.JSONField(_('Conditions'), default=dict)
    # Example: {"time_restriction": "09:00-17:00", "ip_restriction": ["192.168.1.0/24"]}
    
    class Meta:
        verbose_name = _('Role Permission')
        verbose_name_plural = _('Role Permissions')
        unique_together = ('role', 'permission')
    
    def __str__(self):
        return f"{self.role} - {self.permission}"

class UserSession(TimeStampedModel):
    """
    Track user sessions for security and analytics
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')
    session_key = models.CharField(_('Session Key'), max_length=40, unique=True)
    ip_address = models.GenericIPAddressField(_('IP Address'))
    user_agent = models.TextField(_('User Agent'), blank=True)
    login_time = models.DateTimeField(_('Login Time'), auto_now_add=True)
    last_activity = models.DateTimeField(_('Last Activity'), auto_now=True)
    is_active = models.BooleanField(_('Is Active'), default=True)
    
    class Meta:
        verbose_name = _('User Session')
        verbose_name_plural = _('User Sessions')
        ordering = ['-login_time']
    
    def __str__(self):
        return f"{self.user} - {self.login_time}"