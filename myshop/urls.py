from django.contrib import admin
from django.urls import path
from products.views import (home, product_list, product_detail,
                            cart, wishlist, profile, dashboard)
from users.views import register_view, login_view, logout_view
from orders.views import place_order, order_success, my_orders
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home),
    path('shop/', product_list),
    path('product/<int:pk>/', product_detail),
    path('cart/', cart),
    path('wishlist/', wishlist),
    path('profile/', profile),
    path('dashboard/', dashboard),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('place-order/', place_order, name='place_order'),
    path('order-success/<int:order_id>/', order_success,
         name='order_success'),
    path('my-orders/', my_orders, name='my_orders'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)