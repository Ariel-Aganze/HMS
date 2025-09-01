"""
Core models for the Hotel Management System
"""
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.conf import settings
import uuid

class TimeStampedModel(models.Model):
    """
    Abstract model to add timestamp fields to all models
    """
    created_at = models.DateTimeField(_('Created at'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated at'), auto_now=True)
    
    class Meta:
        abstract = True

class HotelConfiguration(models.Model):
    """
    Hotel configuration settings
    """
    # Basic Information
    name = models.CharField(_('Hotel Name'), max_length=200)
    address = models.TextField(_('Address'))
    phone = models.CharField(_('Phone'), max_length=20)
    email = models.EmailField(_('Email'))
    website = models.URLField(_('Website'), blank=True)
    
    # Business Settings
    default_currency = models.CharField(_('Default Currency'), max_length=3, default='USD')
    timezone = models.CharField(_('Timezone'), max_length=50, default='UTC')
    check_in_time = models.TimeField(_('Check-in Time'), default='14:00')
    check_out_time = models.TimeField(_('Check-out Time'), default='12:00')
    
    # Policies
    allow_overbooking = models.BooleanField(_('Allow Overbooking'), default=False)
    overbooking_percentage = models.DecimalField(
        _('Overbooking Percentage'), 
        max_digits=5, 
        decimal_places=2, 
        default=10.00
    )
    deposit_percentage = models.DecimalField(
        _('Deposit Percentage'), 
        max_digits=5, 
        decimal_places=2, 
        default=30.00
    )
    cancellation_hours = models.IntegerField(_('Cancellation Hours'), default=24)
    
    # Appearance
    primary_color = models.CharField(_('Primary Color'), max_length=7, default='#2563eb')
    logo = models.ImageField(_('Logo'), upload_to='hotel/', blank=True)
    favicon = models.ImageField(_('Favicon'), upload_to='hotel/', blank=True)
    
    # Features
    enabled_modules = models.JSONField(_('Enabled Modules'), default=dict)
    business_rules = models.JSONField(_('Business Rules'), default=dict)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('Hotel Configuration')
        verbose_name_plural = _('Hotel Configurations')
    
    def __str__(self):
        return self.name
    
    @classmethod
    def get_config(cls):
        """Get the current hotel configuration"""
        config, created = cls.objects.get_or_create(
            pk=1,
            defaults={
                'name': 'Grand Hotel',
                'address': '123 Hotel Street',
                'phone': '+1234567890',
                'email': 'info@hotel.com',
                'enabled_modules': {
                    'reservations': True,
                    'rooms': True,
                    'customers': True,
                    'staff': True,
                    'pos_restaurant': True,
                    'pos_spa': False,
                    'housekeeping': True,
                    'maintenance': True,
                    'inventory': True,
                    'reports': True,
                }
            }
        )
        return config

class Department(models.Model):
    """
    Hotel departments
    """
    name = models.CharField(_('Department Name'), max_length=100)
    description = models.TextField(_('Description'), blank=True)
    is_active = models.BooleanField(_('Is Active'), default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = _('Department')
        verbose_name_plural = _('Departments')
        ordering = ['name']
    
    def __str__(self):
        return self.name

class Permission(models.Model):
    """
    Custom permission system for granular access control
    """
    MODULE_CHOICES = [
        ('dashboard', _('Dashboard')),
        ('reservations', _('Reservations')),
        ('rooms', _('Room Management')),
        ('customers', _('Customer Management')),
        ('staff', _('Staff Management')),
        ('inventory', _('Inventory')),
        ('billing', _('Billing & Accounting')),
        ('pos', _('Point of Sale')),
        ('reports', _('Reports & Analytics')),
        ('housekeeping', _('Housekeeping')),
        ('maintenance', _('Maintenance')),
        ('settings', _('Settings')),
    ]
    
    ACTION_CHOICES = [
        ('view', _('View/Read')),
        ('create', _('Create/Add')),
        ('edit', _('Edit/Update')),
        ('delete', _('Delete')),
        ('approve', _('Approve')),
        ('export', _('Export Data')),
        ('import', _('Import Data')),
        ('manage', _('Full Management')),
    ]
    
    module = models.CharField(_('Module'), max_length=50, choices=MODULE_CHOICES)
    action = models.CharField(_('Action'), max_length=20, choices=ACTION_CHOICES)
    name = models.CharField(_('Permission Name'), max_length=200)
    codename = models.CharField(_('Codename'), max_length=100, unique=True)
    description = models.TextField(_('Description'), blank=True)
    
    class Meta:
        verbose_name = _('Permission')
        verbose_name_plural = _('Permissions')
        unique_together = ('module', 'action', 'codename')
        ordering = ['module', 'action']
    
    def __str__(self):
        return f"{self.get_module_display()} - {self.name}"

class ActivityLog(models.Model):
    """
    Activity logging for audit trail
    """
    ACTION_CHOICES = [
        ('create', _('Created')),
        ('update', _('Updated')),
        ('delete', _('Deleted')),
        ('login', _('Login')),
        ('logout', _('Logout')),
        ('view', _('Viewed')),
        ('export', _('Exported')),
        ('import', _('Imported')),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    action = models.CharField(_('Action'), max_length=20, choices=ACTION_CHOICES)
    model_name = models.CharField(_('Model'), max_length=100)
    object_id = models.CharField(_('Object ID'), max_length=100, blank=True)
    object_repr = models.CharField(_('Object Representation'), max_length=200)
    changes = models.JSONField(_('Changes'), default=dict)
    ip_address = models.GenericIPAddressField(_('IP Address'), null=True, blank=True)
    user_agent = models.TextField(_('User Agent'), blank=True)
    timestamp = models.DateTimeField(_('Timestamp'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Activity Log')
        verbose_name_plural = _('Activity Logs')
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.user} {self.get_action_display()} {self.model_name} at {self.timestamp}"

class Notification(models.Model):
    """
    System notifications
    """
    TYPE_CHOICES = [
        ('info', _('Information')),
        ('success', _('Success')),
        ('warning', _('Warning')),
        ('error', _('Error')),
    ]
    
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(_('Title'), max_length=200)
    message = models.TextField(_('Message'))
    notification_type = models.CharField(_('Type'), max_length=10, choices=TYPE_CHOICES, default='info')
    is_read = models.BooleanField(_('Is Read'), default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = _('Notification')
        verbose_name_plural = _('Notifications')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.recipient}"