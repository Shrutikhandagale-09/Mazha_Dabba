from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import CustomUserCreationForm
from django.contrib.auth.decorators import login_required
from menu.models import TiffinItem
from orders.models import Order
from users.models import User
from django.contrib.auth import update_session_auth_hash
from django.contrib import messages
def welcome(request):
    return render(request, 'welcome.html')


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            # Redirect based on role
            role = user.role.lower() if user.role else ''
            if role == 'customer':
                return redirect('customer_dashboard')
            elif role == 'admin':
                return redirect('admin_dashboard')
            elif role == 'delivery_boy':
                return redirect('delivery_dashboard')
            else:
                return redirect('welcome')  # fallback
    else:
        form = CustomUserCreationForm()
    return render(request, 'registration.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)

            # Ensure role is lowercase for comparison
            role = (user.role or '').lower()

            # Redirect based on role
            if role == 'customer':
                return redirect('customer_dashboard')
            elif role == 'admin':
                return redirect('admin_dashboard')
            elif role == 'delivery_boy':
                return redirect('delivery_dashboard')
            else:
                # Fallback: redirect to a safe page or logout
                return redirect('welcome')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


@login_required
def user_logout(request):
    logout(request)
    return redirect('welcome')


@login_required
def customer_dashboard(request):
    menu_count = TiffinItem.objects.filter(available=True).count()
    orders_count = Order.objects.filter(customer=request.user).count()
    return render(request, 'users/dashboards/customer_dashboard.html', {
        'menu_count': menu_count,
        'orders_count': orders_count
    })


@login_required
def admin_dashboard(request):
    total_orders = Order.objects.count()
    total_customers = User.objects.filter(role='customer').count()
    menu_items = TiffinItem.objects.all()
    
    # Get all delivered orders
    delivered_orders = Order.objects.filter(status='Delivered').order_by('-id')

    return render(request, 'users/dashboards/admin_dashboard.html', {
        'total_orders': total_orders,
        'total_customers': total_customers,
        'menu_items': menu_items,
        'delivered_orders': delivered_orders
    })



@login_required
def delivery_dashboard(request):
    # Orders currently assigned and out for delivery
    assigned_orders = Order.objects.filter(delivery_boy=request.user).exclude(status='Delivered')
    
    # Orders already delivered by this delivery boy
    delivered_orders = Order.objects.filter(delivery_boy=request.user, status='Delivered')

    return render(request, 'users/dashboards/delivery_dashboard.html', {
        'assigned_orders': assigned_orders,
        'delivered_orders': delivered_orders
    })


@login_required
def edit_profile(request):
    user = request.user
    if request.method == "POST":
        user.fullname = request.POST.get("fullname")
        user.email = request.POST.get("email")
        user.phone = request.POST.get("phone")

        # Handle password change
        password = request.POST.get("password")
        if password:
            user.set_password(password)
            update_session_auth_hash(request, user)  # keep user logged in

        # Handle profile picture upload
        if "profile_picture" in request.FILES:
            user.profile_picture = request.FILES["profile_picture"]

        user.save()
        messages.success(request, "Profile updated successfully!")
        return redirect('customer_dashboard')

    return render(request, 'users/edit_profile.html', {"user": user})