"""Cấu hình Django cho dự án config.

Xem hướng dẫn cấu hình tại:
https://docs.djangoproject.com/en/5.2/topics/settings/

Tra cứu danh sách đầy đủ các thiết lập tại:
https://docs.djangoproject.com/en/5.2/ref/settings/
"""

from pathlib import Path
import os

# Tạo đường dẫn đến các thư mục trong dự án, ví dụ: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Các thiết lập phát triển nhanh, không phù hợp để dùng trực tiếp khi triển khai.
# Xem danh sách cần kiểm tra trước khi triển khai:
# https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# CẢNH BÁO BẢO MẬT: giữ bí mật khóa dùng trong môi trường thực tế.
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'dev-only-change-this-before-deploying',
)

# CẢNH BÁO BẢO MẬT: không bật chế độ gỡ lỗi khi triển khai.
DEBUG = os.environ.get('DJANGO_DEBUG', 'true').lower() == 'true'

ALLOWED_HOSTS = os.environ.get(
    'DJANGO_ALLOWED_HOSTS',
    '127.0.0.1,localhost',
).split(',')


# Khai báo các ứng dụng

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Ứng dụng cửa hàng đồ gỗ
    'products',
    'customers',
    'orders',
    'invoices',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'


# Cơ sở dữ liệu
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases


if os.environ.get('DB_ENGINE', 'mssql') == 'sqlite3':
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        },
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'mssql',
            'NAME': os.environ.get('DB_NAME', 'DoGoshop'),
            'USER': os.environ.get('DB_USER', 'sa'),
            'PASSWORD': os.environ.get('DB_PASSWORD', ''),
            'HOST': os.environ.get('DB_HOST', '127.0.0.1'),
            'PORT': os.environ.get('DB_PORT', '14331'),
            'OPTIONS': {
                'driver': os.environ.get(
                    'DB_DRIVER',
                    'ODBC Driver 18 for SQL Server',
                ),
                'extra_params': 'Encrypt=yes;TrustServerCertificate=yes;',
            },
        },
    }



# Kiểm tra độ an toàn của mật khẩu
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Ngôn ngữ và múi giờ
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'vi'

TIME_ZONE = 'Asia/Ho_Chi_Minh'

USE_I18N = True

USE_TZ = True


# Tệp tĩnh (CSS, JavaScript, hình ảnh)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'
MEDIA_URL = 'media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Kiểu trường khóa chính mặc định
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
