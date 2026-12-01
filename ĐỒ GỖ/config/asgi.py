"""Cấu hình ASGI cho dự án config.

Biến ``application`` ở cấp mô-đun là điểm gọi vào ứng dụng ASGI.
Xem hướng dẫn tại:
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_asgi_application()
