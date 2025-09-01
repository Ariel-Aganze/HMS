"""
Custom middleware for Hotel Management System
"""
import pytz
from django.utils import timezone
from django.conf import settings
from core.models import HotelConfiguration

class TimezoneMiddleware:
    """
    Middleware to set timezone based on hotel configuration
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            config = HotelConfiguration.get_config()
            tzname = config.timezone
            if tzname:
                timezone.activate(pytz.timezone(tzname))
            else:
                timezone.deactivate()
        except Exception:
            timezone.deactivate()
            
        response = self.get_response(request)
        return response