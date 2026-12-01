from django.urls import path
from . import views


app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='list'),
    path('san-pham/<int:product_id>/', views.product_detail, name='detail'),
    path('gio-hang/', views.cart_detail, name='cart'),
    path('gio-hang/them/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('gio-hang/cap-nhat/', views.update_cart, name='update_cart'),
]
