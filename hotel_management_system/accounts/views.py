"""
Accounts views
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import View, ListView, DetailView, CreateView, UpdateView
from django.contrib import messages
from django.utils.translation import gettext as _
from django.urls import reverse_lazy
from django.db.models import Q
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.contrib.auth.forms import AuthenticationForm

from .models import User, Role, UserRole, RolePermission
from .forms import CustomUserCreationForm, UserUpdateForm, RoleForm
from core.models import Permission, ActivityLog

class CustomAuthenticationForm(AuthenticationForm):
    """
    Custom authentication form with styled fields
    """
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.fields['username'].widget.attrs.update({
            'class': 'appearance-none relative block w-full pl-10 pr-3 py-3 border border-gray-300 dark:border-gray-600 placeholder-gray-500 dark:placeholder-gray-400 text-gray-900 dark:text-white bg-white dark:bg-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent focus:z-10 sm:text-sm transition-colors',
            'placeholder': _('Enter your username')
        })
        
        self.fields['password'].widget.attrs.update({
            'class': 'appearance-none relative block w-full pl-10 pr-10 py-3 border border-gray-300 dark:border-gray-600 placeholder-gray-500 dark:placeholder-gray-400 text-gray-900 dark:text-white bg-white dark:bg-gray-700 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent focus:z-10 sm:text-sm transition-colors',
            'placeholder': _('Enter your password')
        })

class CustomLoginView(LoginView):
    """
    Custom login view with enhanced features
    """
    template_name = 'accounts/login.html'
    form_class = CustomAuthenticationForm
    redirect_authenticated_user = True
    
    def get_success_url(self):
        """Redirect to dashboard after successful login"""
        return reverse_lazy('core:dashboard')
    
    def form_valid(self, form):
        """Log successful login"""
        response = super().form_valid(form)
        
        # Create activity log
        ActivityLog.objects.create(
            user=self.request.user,
            action='login',
            model_name='User',
            object_repr=str(self.request.user),
            ip_address=self.get_client_ip(),
            user_agent=self.request.META.get('HTTP_USER_AGENT', '')
        )
        
        messages.success(self.request, _('Welcome back, {}!').format(self.request.user.get_full_name() or self.request.user.username))
        return response
    
    def get_client_ip(self):
        """Get client IP address"""
        x_forwarded_for = self.request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = self.request.META.get('REMOTE_ADDR')
        return ip
    
class RegisterView(View):
    """
    User registration view for guests
    """
    template_name = 'accounts/register.html'
    
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('core:dashboard')
        return render(request, self.template_name)
    
    def post(self, request):
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        phone = request.POST.get('phone')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        # Validation
        if not all([username, email, first_name, last_name, password1, password2]):
            messages.error(request, _('Please fill in all required fields.'))
            return render(request, self.template_name)
        
        if password1 != password2:
            messages.error(request, _('Passwords do not match.'))
            return render(request, self.template_name)
        
        if len(password1) < 8:
            messages.error(request, _('Password must be at least 8 characters long.'))
            return render(request, self.template_name)
        
        if User.objects.filter(username=username).exists():
            messages.error(request, _('Username already exists.'))
            return render(request, self.template_name)
        
        if User.objects.filter(email=email).exists():
            messages.error(request, _('Email already registered.'))
            return render(request, self.template_name)
        
        try:
            # Create user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password1,
                first_name=first_name,
                last_name=last_name,
                phone=phone or '',
                user_type='customer'  # Default to customer for public registration
            )
            
            # Log them in
            login(request, user)
            
            # Create activity log
            ActivityLog.objects.create(
                user=user,
                action='create',
                model_name='User',
                object_id=str(user.id),
                object_repr=str(user),
                ip_address=self.get_client_ip(request)
            )
            
            messages.success(request, _('Welcome! Your account has been created successfully.'))
            
            # Redirect to booking if they came from there, otherwise dashboard
            next_url = request.GET.get('next', 'website:booking')
            return redirect(next_url)
            
        except Exception as e:
            messages.error(request, _('An error occurred while creating your account. Please try again.'))
            return render(request, self.template_name)
    
    def get_client_ip(self, request):
        """Get client IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

class ProfileView(LoginRequiredMixin, View):
    """
    User profile view
    """
    template_name = 'accounts/profile.html'
    
    def get(self, request):
        context = {
            'user': request.user,
            'recent_activities': ActivityLog.objects.filter(user=request.user).order_by('-timestamp')[:10]
        }
        return render(request, self.template_name, context)

class EditProfileView(LoginRequiredMixin, UpdateView):
    """
    Edit user profile
    """
    model = User
    template_name = 'accounts/edit_profile.html'
    fields = ['first_name', 'last_name', 'email', 'phone', 'avatar', 'preferred_language', 'theme_preference']
    success_url = reverse_lazy('accounts:profile')
    
    def get_object(self):
        return self.request.user
    
    def form_valid(self, form):
        messages.success(self.request, _('Profile updated successfully!'))
        return super().form_valid(form)

class AdminRequiredMixin(UserPassesTestMixin):
    """
    Mixin to require admin access
    """
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_admin

class UserListView(AdminRequiredMixin, ListView):
    """
    List all users (admin only)
    """
    model = User
    template_name = 'accounts/user_list.html'
    context_object_name = 'users'
    paginate_by = 20
    
    def get_queryset(self):
        queryset = User.objects.select_related('department').order_by('-date_joined')
        
        # Search functionality
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(username__icontains=search) |
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(email__icontains=search)
            )
        
        # Filter by user type
        user_type = self.request.GET.get('user_type')
        if user_type:
            queryset = queryset.filter(user_type=user_type)
        
        # Filter by department
        department = self.request.GET.get('department')
        if department:
            queryset = queryset.filter(department_id=department)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search'] = self.request.GET.get('search', '')
        context['selected_user_type'] = self.request.GET.get('user_type', '')
        context['selected_department'] = self.request.GET.get('department', '')
        from core.models import Department
        context['departments'] = Department.objects.filter(is_active=True)
        context['user_types'] = User.USER_TYPE_CHOICES
        return context

class CreateUserView(AdminRequiredMixin, CreateView):
    """
    Create new user (admin only)
    """
    model = User
    form_class = CustomUserCreationForm
    template_name = 'accounts/create_user.html'
    success_url = reverse_lazy('accounts:user_list')
    
    def form_valid(self, form):
        messages.success(self.request, _('User created successfully!'))
        
        # Create activity log
        response = super().form_valid(form)
        ActivityLog.objects.create(
            user=self.request.user,
            action='create',
            model_name='User',
            object_id=str(self.object.id),
            object_repr=str(self.object)
        )
        return response

class UserDetailView(AdminRequiredMixin, DetailView):
    """
    User detail view (admin only)
    """
    model = User
    template_name = 'accounts/user_detail.html'
    context_object_name = 'profile_user'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user_roles'] = self.object.user_roles.filter(is_active=True).select_related('role', 'role__department')
        context['recent_activities'] = ActivityLog.objects.filter(user=self.object).order_by('-timestamp')[:10]
        return context

class EditUserView(AdminRequiredMixin, UpdateView):
    """
    Edit user (admin only)
    """
    model = User
    form_class = UserUpdateForm
    template_name = 'accounts/edit_user.html'
    
    def get_success_url(self):
        return reverse_lazy('accounts:user_detail', kwargs={'pk': self.object.pk})
    
    def form_valid(self, form):
        messages.success(self.request, _('User updated successfully!'))
        
        # Create activity log
        ActivityLog.objects.create(
            user=self.request.user,
            action='update',
            model_name='User',
            object_id=str(self.object.id),
            object_repr=str(self.object)
        )
        return super().form_valid(form)

class DeactivateUserView(AdminRequiredMixin, View):
    """
    Deactivate/activate user (admin only)
    """
    def post(self, request, pk):
        user = get_object_or_404(User, pk=pk)
        
        # Don't allow deactivating superusers or self
        if user.is_superuser or user == request.user:
            messages.error(request, _('Cannot deactivate this user.'))
            return redirect('accounts:user_detail', pk=pk)
        
        user.is_active = not user.is_active
        user.save()
        
        action = 'activated' if user.is_active else 'deactivated'
        messages.success(request, _('User {} successfully.').format(_(action)))
        
        # Create activity log
        ActivityLog.objects.create(
            user=request.user,
            action='update',
            model_name='User',
            object_id=str(user.id),
            object_repr=str(user),
            changes={'is_active': user.is_active}
        )
        
        return redirect('accounts:user_detail', pk=pk)

class RoleListView(AdminRequiredMixin, ListView):
    """
    List all roles (admin only)
    """
    model = Role
    template_name = 'accounts/role_list.html'
    context_object_name = 'roles'
    
    def get_queryset(self):
        return Role.objects.select_related('department').order_by('department__name', 'name')

class CreateRoleView(AdminRequiredMixin, CreateView):
    """
    Create new role (admin only)
    """
    model = Role
    form_class = RoleForm
    template_name = 'accounts/create_role.html'
    success_url = reverse_lazy('accounts:role_list')
    
    def form_valid(self, form):
        messages.success(self.request, _('Role created successfully!'))
        return super().form_valid(form)

class RoleDetailView(AdminRequiredMixin, DetailView):
    """
    Role detail view (admin only)
    """
    model = Role
    template_name = 'accounts/role_detail.html'
    context_object_name = 'role'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['role_permissions'] = self.object.permissions.select_related('permission')
        context['users_with_role'] = UserRole.objects.filter(role=self.object, is_active=True).select_related('user')
        return context

class EditRoleView(AdminRequiredMixin, UpdateView):
    """
    Edit role (admin only)
    """
    model = Role
    form_class = RoleForm
    template_name = 'accounts/edit_role.html'
    
    def get_success_url(self):
        return reverse_lazy('accounts:role_detail', kwargs={'pk': self.object.pk})
    
    def form_valid(self, form):
        messages.success(self.request, _('Role updated successfully!'))
        return super().form_valid(form)

class RolePermissionsView(AdminRequiredMixin, View):
    """
    Manage role permissions (admin only)
    """
    template_name = 'accounts/role_permissions.html'
    
    def get(self, request, pk):
        role = get_object_or_404(Role, pk=pk)
        permissions = Permission.objects.all().order_by('module', 'action')
        role_permissions = set(role.permissions.values_list('permission_id', flat=True))
        
        # Group permissions by module
        grouped_permissions = {}
        for permission in permissions:
            if permission.module not in grouped_permissions:
                grouped_permissions[permission.module] = []
            grouped_permissions[permission.module].append({
                'permission': permission,
                'has_permission': permission.id in role_permissions
            })
        
        context = {
            'role': role,
            'grouped_permissions': grouped_permissions
        }
        return render(request, self.template_name, context)
    
    def post(self, request, pk):
        role = get_object_or_404(Role, pk=pk)
        permission_ids = request.POST.getlist('permissions')
        
        # Clear existing permissions
        RolePermission.objects.filter(role=role).delete()
        
        # Add new permissions
        for permission_id in permission_ids:
            permission = get_object_or_404(Permission, pk=permission_id)
            RolePermission.objects.create(
                role=role,
                permission=permission,
                granted_by=request.user
            )
        
        messages.success(request, _('Role permissions updated successfully!'))
        return redirect('accounts:role_detail', pk=pk)

class PermissionManagementView(AdminRequiredMixin, View):
    """
    Comprehensive permission management interface (admin only)
    """
    template_name = 'accounts/permission_management.html'
    
    def get(self, request):
        from core.models import Department
        
        context = {
            'departments': Department.objects.filter(is_active=True),
            'roles': Role.objects.filter(is_active=True).select_related('department'),
            'permissions': Permission.objects.all().order_by('module', 'action'),
            'users': User.objects.filter(is_active=True).select_related('department'),
        }
        return render(request, self.template_name, context)