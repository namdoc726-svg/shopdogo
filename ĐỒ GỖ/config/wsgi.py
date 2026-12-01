"""Cấu hình WSGI cho dự án config.

Biến ``application`` ở cấp mô-đun là điểm gọi vào ứng dụng WSGI.
Xem hướng dẫn tại:
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()
