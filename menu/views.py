from django.shortcuts import render, redirect, get_object_or_404
from .models import TiffinItem
from django.contrib.auth.decorators import login_required
from orders.models import Order
from users.models import User
from .forms import TiffinItemForm

@login_required
def menu_list(request):
    items = TiffinItem.objects.filter(available=True)
    return render(request, 'menu/menu_list.html', {'items': items})

@login_required
def add_item(request):
    if request.user.role != 'admin':
        return redirect('welcome')
    if request.method == 'POST':
        name = request.POST['name']
        description = request.POST['description']
        price = request.POST['price']
        image = request.FILES['image']
        TiffinItem.objects.create(name=name, description=description, price=price, image=image)
        return redirect('add_item')
    return render(request, 'menu/add_item.html')
def edit_item(request, item_id):
    item = get_object_or_404(TiffinItem, id=item_id)
    if request.method == 'POST':
        form = TiffinItemForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = TiffinItemForm(instance=item)
    return render(request, 'menu/add_item.html', {'form': form, 'edit': True})

def delete_item(request, item_id):
    item = get_object_or_404(TiffinItem, id=item_id)
    item.delete()
    return redirect('menu_list')

def toggle_availability(request, item_id):
    item = get_object_or_404(TiffinItem, id=item_id)
    item.available = not item.available
    item.save()
    return redirect('menu_list')