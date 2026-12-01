"""Khai báo các đường dẫn URL cho dự án config."""
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('products.urls')),
    path('', include('orders.urls')),
]

admin.site.site_header = 'Quản trị ĐỒ GỖ THƠM SỨC'
admin.site.site_title = 'Quản lý cửa hàng'
admin.site.index_title = 'Bảng điều khiển'

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
