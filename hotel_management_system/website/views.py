"""
Website views for the public-facing hotel website
"""
from django.shortcuts import render, redirect
from django.views.generic import View, TemplateView
from django.contrib import messages
from django.utils.translation import gettext as _
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
from core.models import HotelConfiguration
import json
from datetime import datetime, timedelta

class HomeView(TemplateView):
    """
    Beautiful hotel homepage with booking widget
    """
    template_name = 'website/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        config = HotelConfiguration.get_config()
        
        context.update({
            'config': config,
            'hero_title': _('Wherever You Go, Stay With Us!'),
            'hero_subtitle': _('Experience luxury and comfort in the heart of the city'),
            'check_in_date': (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d'),
            'check_out_date': (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d'),
            'adults': 2,
            'children': 0,
        })
        return context

class RoomsView(TemplateView):
    """
    Hotel rooms showcase
    """
    template_name = 'website/rooms.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Sample room data - will be replaced with real data when rooms module is ready
        context['room_types'] = [
            {
                'name': _('Standard Room'),
                'price': 150,
                'image': '/static/images/rooms/standard.jpg',
                'features': [_('Free WiFi'), _('Air Conditioning'), _('Room Service'), _('Flat Screen TV')],
                'size': '25 m²',
                'occupancy': 2,
                'description': _('Comfortable and elegant standard room with modern amenities.')
            },
            {
                'name': _('Deluxe Suite'),
                'price': 280,
                'image': '/static/images/rooms/deluxe.jpg',
                'features': [_('Free WiFi'), _('Minibar'), _('Balcony'), _('Premium Bedding'), _('Room Service')],
                'size': '45 m²',
                'occupancy': 4,
                'description': _('Spacious suite with separate living area and stunning city views.')
            },
            {
                'name': _('Presidential Suite'),
                'price': 500,
                'image': '/static/images/rooms/presidential.jpg',
                'features': [_('Private Butler'), _('Jacuzzi'), _('Panoramic View'), _('Premium Bar'), _('Concierge')],
                'size': '80 m²',
                'occupancy': 6,
                'description': _('Ultimate luxury experience with exclusive amenities and services.')
            }
        ]
        return context

class ServicesView(TemplateView):
    """
    Hotel services and amenities
    """
    template_name = 'website/services.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        context['services'] = [
            {
                'name': _('Fine Dining Restaurant'),
                'icon': 'fas fa-utensils',
                'description': _('Experience culinary excellence with our world-class restaurant featuring international cuisine.'),
                'image': '/static/images/services/restaurant.jpg'
            },
            {
                'name': _('Luxury Spa & Wellness'),
                'icon': 'fas fa-spa',
                'description': _('Rejuvenate your body and mind with our premium spa treatments and wellness facilities.'),
                'image': '/static/images/services/spa.jpg'
            },
            {
                'name': _('Fitness Center'),
                'icon': 'fas fa-dumbbell',
                'description': _('Stay fit with our state-of-the-art gym equipment and personal training services.'),
                'image': '/static/images/services/gym.jpg'
            },
            {
                'name': _('Business Center'),
                'icon': 'fas fa-briefcase',
                'description': _('Complete business facilities including meeting rooms and high-speed internet.'),
                'image': '/static/images/services/business.jpg'
            },
            {
                'name': _('Concierge Services'),
                'icon': 'fas fa-concierge-bell',
                'description': _('24/7 concierge service to assist with reservations, tours, and local recommendations.'),
                'image': '/static/images/services/concierge.jpg'
            },
            {
                'name': _('Pool & Recreation'),
                'icon': 'fas fa-swimmer',
                'description': _('Relax by our infinity pool with poolside service and recreational activities.'),
                'image': '/static/images/services/pool.jpg'
            }
        ]
        return context

class AboutView(TemplateView):
    """
    About the hotel
    """
    template_name = 'website/about.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        config = HotelConfiguration.get_config()
        
        context.update({
            'config': config,
            'story_title': _('A New Vision Of Luxury'),
            'story_content': _('Our hotel represents the perfect blend of modern luxury and timeless elegance. Each detail has been carefully crafted to provide an unforgettable experience for our guests.'),
            'stats': [
                {'number': '150+', 'label': _('Luxury Rooms')},
                {'number': '20+', 'label': _('Years Experience')},
                {'number': '50K+', 'label': _('Happy Guests')},
                {'number': '5⭐', 'label': _('Star Rating')},
            ]
        })
        return context

class ContactView(View):
    """
    Contact page with form handling
    """
    template_name = 'website/contact.html'
    
    def get(self, request):
        config = HotelConfiguration.get_config()
        return render(request, self.template_name, {'config': config})
    
    def post(self, request):
        # Handle contact form submission
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        if all([name, email, subject, message]):
            try:
                # Send email notification
                send_mail(
                    subject=f"Contact Form: {subject}",
                    message=f"From: {name} ({email})\n\nMessage:\n{message}",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[HotelConfiguration.get_config().email],
                    fail_silently=False,
                )
                
                messages.success(request, _('Thank you for your message. We will get back to you soon!'))
            except Exception:
                messages.error(request, _('Sorry, there was an error sending your message. Please try again.'))
        else:
            messages.error(request, _('Please fill in all required fields.'))
        
        return redirect('website:contact')

class BookingView(View):
    """
    Online booking interface
    """
    template_name = 'website/booking.html'
    
    def get(self, request):
        config = HotelConfiguration.get_config()
        
        # Get booking parameters from URL
        check_in = request.GET.get('check_in', (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d'))
        check_out = request.GET.get('check_out', (datetime.now() + timedelta(days=3)).strftime('%Y-%m-%d'))
        adults = request.GET.get('adults', 2)
        children = request.GET.get('children', 0)
        
        context = {
            'config': config,
            'check_in': check_in,
            'check_out': check_out,
            'adults': adults,
            'children': children,
            'available_rooms': self.get_available_rooms(check_in, check_out, adults, children)
        }
        
        return render(request, self.template_name, context)
    
    def post(self, request):
        # Handle booking form submission
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            # AJAX request for availability check
            check_in = request.POST.get('check_in')
            check_out = request.POST.get('check_out')
            adults = request.POST.get('adults')
            children = request.POST.get('children')
            
            available_rooms = self.get_available_rooms(check_in, check_out, adults, children)
            
            return JsonResponse({
                'success': True,
                'rooms': available_rooms
            })
        
        # Regular form submission for booking
        messages.info(request, _('Booking system will be available soon. Please call us to make a reservation.'))
        return redirect('website:contact')
    
    def get_available_rooms(self, check_in, check_out, adults, children):
        """Get available rooms for the given dates and occupancy"""
        # This will be replaced with real availability check when rooms module is ready
        return [
            {
                'id': 1,
                'name': _('Standard Room'),
                'price': 150,
                'image': '/static/images/rooms/standard.jpg',
                'features': [_('Free WiFi'), _('Air Conditioning'), _('Room Service')],
                'available_count': 5
            },
            {
                'id': 2,
                'name': _('Deluxe Suite'),
                'price': 280,
                'image': '/static/images/rooms/deluxe.jpg',
                'features': [_('Free WiFi'), _('Minibar'), _('Balcony'), _('Premium Bedding')],
                'available_count': 3
            }
        ]

class AvailabilityCheckView(View):
    """
    AJAX endpoint for checking room availability
    """
    def post(self, request):
        if not request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'error': 'Invalid request'}, status=400)
        
        try:
            data = json.loads(request.body)
            check_in = data.get('check_in')
            check_out = data.get('check_out')
            adults = data.get('adults', 1)
            children = data.get('children', 0)
            
            # For now, return sample data
            available_rooms = [
                {
                    'id': 1,
                    'name': _('Standard Room'),
                    'price': 150,
                    'available': True,
                    'count': 5
                },
                {
                    'id': 2,
                    'name': _('Deluxe Suite'),
                    'price': 280,
                    'available': True,
                    'count': 3
                }
            ]
            
            return JsonResponse({
                'success': True,
                'rooms': available_rooms,
                'check_in': check_in,
                'check_out': check_out,
                'total_nights': (datetime.strptime(check_out, '%Y-%m-%d') - datetime.strptime(check_in, '%Y-%m-%d')).days
            })
        
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)