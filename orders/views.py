from django.shortcuts import render, redirect, get_object_or_404
from .models import Order
from menu.models import TiffinItem
from users.models import User
from django.contrib.auth.decorators import login_required
from django.conf import settings
import random
from django.contrib import messages
@login_required
def place_order(request, item_id):
    if request.user.role != 'customer':
        return redirect('welcome')
    item = get_object_or_404(TiffinItem, id=item_id)
    if request.method == 'POST':
        quantity = int(request.POST['quantity'])
        payment_method = request.POST['payment_method']
        Order.objects.create(customer=request.user, item=item, quantity=quantity, payment_method=payment_method)
        return redirect('order_history')
    return render(request, 'orders/place_order.html', {'item': item})

@login_required
def order_history(request):
    if request.user.role == 'customer':
        orders = Order.objects.filter(customer=request.user)
    elif request.user.role == 'delivery_boy':  # ✅ corrected role name
        orders = Order.objects.filter(delivery_boy=request.user)
    elif request.user.role == 'admin':
        orders = Order.objects.all()
    else:
        orders = Order.objects.none()  # fallback so it's always defined

    for order in orders:
        order.total_amount = order.item.price * order.quantity

    return render(request, 'orders/order_history.html', {'orders': orders})

@login_required
def assign_delivery(request, order_id):
    if request.user.role != 'admin':
        return redirect('welcome')
    order = get_object_or_404(Order, id=order_id)
    delivery_boys = User.objects.filter(role='delivery_boy')
    if request.method == 'POST':
        boy_id = request.POST['delivery_boy']
        order.delivery_boy = User.objects.get(id=boy_id)
        order.status = "Out for delivery"
        order.otp = str(random.randint(100000, 999999))
        order.save()
        return redirect('order_history')
    return render(request, 'orders/assign_delivery.html', {'order': order, 'delivery_boys': delivery_boys})

@login_required
def mark_delivered(request, order_id):
    order = get_object_or_404(Order, id=order_id)

    # Only allow the assigned delivery boy
    if request.user.role != 'delivery_boy' or order.delivery_boy != request.user:
        return redirect('welcome')

    if request.method == 'POST':
        otp = request.POST.get('otp')
        feedback = request.POST.get('feedback')
        rating = request.POST.get('rating')

        if otp == order.otp:
            order.status = "Delivered"
            if feedback:
                order.feedback = feedback
            if rating:
                order.rating = int(rating)
            order.save()
            return redirect('delivery_dashboard')
        else:
            messages.error(request, "Incorrect OTP. Please try again.")

    return redirect('delivery_dashboard')




@login_required
def mock_pay_order(request, order_id):
    order = get_object_or_404(Order, id=order_id, customer=request.user)
    total_amount = order.item.price * order.quantity
    if request.method == 'POST':
        # Mark the order as paid
        order.is_paid = True
        order.payment_method = request.POST.get('payment_method', 'Mock Payment')
        order.save()
        messages.success(request, f'Payment successful for Order #{order.id}!')
        return redirect('order_history')
    
    return render(request, 'orders/mock_payment.html', {'order': order, 'total_amount': total_amount})

@login_required
def delivered_orders(request):
    if request.user.role == "delivery":
        # Show only the orders delivered by this delivery boy
        orders = Order.objects.filter(delivery_boy=request.user, status="Delivered")
    elif request.user.role == "admin":
        # Admin can see all delivered orders
        orders = Order.objects.filter(status="Delivered")
    else:
        # Other roles cannot access
        orders = []

    return render(request, "orders/delivered_orders.html", {"orders": orders})