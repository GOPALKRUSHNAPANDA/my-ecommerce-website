from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from .models import Product, Category, Review
from orders.models import Order

def home(request):
    return render(request, 'home.html')

def product_list(request):
    products = Product.objects.all()
    categories = Category.objects.all()

    search_query = request.GET.get('search', '')
    if search_query:
        products = products.filter(name__icontains=search_query)

    category_id = request.GET.get('category', '')
    if category_id:
        products = products.filter(category__id=category_id)

    return render(request, 'products/product_list.html', {
        'products': products,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
    })

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    reviews = Review.objects.filter(product=product)
    related = Product.objects.filter(
        category=product.category).exclude(pk=pk)[:4]

    if request.method == 'POST':
        if request.user.is_authenticated:
            rating  = request.POST.get('rating', 5)
            comment = request.POST.get('comment', '')
            Review.objects.create(
                product=product,
                user=request.user,
                rating=rating,
                comment=comment
            )
            return redirect(f'/product/{pk}/')

    return render(request, 'products/product_detail.html', {
        'product': product,
        'reviews': reviews,
        'related': related,
    })

def cart(request):
    return render(request, 'cart.html')

def wishlist(request):
    return render(request, 'wishlist.html')

@login_required(login_url='/login/')
def profile(request):
    return render(request, 'users/profile.html')

@staff_member_required(login_url='/login/')
def dashboard(request):
    total_orders   = Order.objects.count()
    total_users    = User.objects.count()
    total_products = Product.objects.count()
    total_revenue  = sum(o.total for o in Order.objects.all())
    recent_orders  = Order.objects.order_by('-created_at')[:10]

    return render(request, 'dashboard.html', {
        'total_orders':   total_orders,
        'total_users':    total_users,
        'total_products': total_products,
        'total_revenue':  total_revenue,
        'recent_orders':  recent_orders,
    })