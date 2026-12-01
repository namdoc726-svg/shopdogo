from django.urls import path
from . import views


app_name = 'orders'

urlpatterns = [
    path('thanh-toan/', views.checkout, name='checkout'),
    path('dat-hang-thanh-cong/<str:order_number>/', views.order_success, name='success'),
]
