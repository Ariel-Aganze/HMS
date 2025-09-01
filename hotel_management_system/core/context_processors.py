"""
Context processors for HMS
"""
from core.models import HotelConfiguration

def hotel_settings(request):
    """
    Add hotel configuration to all template contexts
    """
    try:
        config = HotelConfiguration.get_config()
        return {
            'hotel_config': config,
            'hotel_name': config.name,
            'hotel_primary_color': config.primary_color,
            'hotel_currency': config.default_currency,
        }
    except Exception:
        return {
            'hotel_config': None,
            'hotel_name': 'Hotel Management System',
            'hotel_primary_color': '#2563eb',
            'hotel_currency': 'USD',
        }