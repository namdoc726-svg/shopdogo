# Được Django 5.2.19 tạo vào ngày 2026-12-01 15:21.

import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('products', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='product',
            name='price',
            field=models.DecimalField(decimal_places=0, help_text='Nhập số tiền bằng VNĐ, chỉ dùng chữ số. Ví dụ: 150000.', max_digits=15, validators=[django.core.validators.MinValueValidator(0)], verbose_name='Giá bán (VNĐ)'),
        ),
    ]
