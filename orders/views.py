from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from products.models import Product
import json

@login_required(login_url='/login/')
def place_order(request):
    if request.method == 'POST':
        cart_data = request.POST.get('cart_data', '[]')
        cart_items = json.loads(cart_data)

        if not cart_items:
            return redirect('/cart/')

        # Calculate total
        total = sum(float(item['price']) for item in cart_items)

        # Create order
        order = Order.objects.create(
            user=request.user,
            total=total
        )

        # Create order items
        for item in cart_items:
            try:
                product = Product.objects.get(name=item['name'])
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=1,
                    price=item['price']
                )
            except Product.DoesNotExist:
                pass

        return redirect(f'/order-success/{order.id}/')

    return redirect('/cart/')

@login_required(login_url='/login/')
def order_success(request, order_id):
    order = Order.objects.get(id=order_id)
    items = OrderItem.objects.filter(order=order)
    return render(request, 'orders/order_success.html', {
        'order': order,
        'items': items
    })

@login_required(login_url='/login/')
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/my_orders.html', {'orders': orders})