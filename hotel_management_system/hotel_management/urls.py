"""hotel_management URL Configuration"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.views.i18n import set_language

urlpatterns = [
    # Language switching
    path('set_language/', set_language, name='set_language'),
]

# URLs with language prefix
urlpatterns += i18n_patterns(
    # Admin
    path('admin/', admin.site.urls),
    
    # Public website
    path('', include('website.urls', namespace='website')),
    
    # Dashboard/Management URLs
    path('dashboard/', include('core.urls', namespace='core')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('rooms/', include('rooms.urls', namespace='rooms')),
    path('reservations/', include('reservations.urls', namespace='reservations')),
    path('customers/', include('customers.urls', namespace='customers')),
    path('staff/', include('staff.urls', namespace='staff')),
    path('payments/', include('payments.urls', namespace='payments')),
    
    # API URLs
    path('api/v1/', include([
        path('auth/', include('accounts.api.urls')),
        path('rooms/', include('rooms.api.urls')),
        path('reservations/', include('reservations.api.urls')),
        path('customers/', include('customers.api.urls')),
        path('staff/', include('staff.api.urls')),
        path('payments/', include('payments.api.urls')),
    ])),
)

# Static and media files
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Admin site customization
admin.site.site_header = "HMS Administration"
admin.site.site_title = "Hotel Management System"
admin.site.index_title = "Welcome to HMS Administration"