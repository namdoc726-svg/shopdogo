# Được Django 5.2.19 tạo vào ngày 2026-12-01 15:02.

import django.db.models.deletion
import invoices.models
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('orders', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='Invoice',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('invoice_number', models.CharField(default=invoices.models.generate_invoice_number, max_length=36, unique=True, verbose_name='Số hóa đơn')),
                ('issued_at', models.DateTimeField(auto_now_add=True, verbose_name='Ngày lập')),
                ('notes', models.TextField(blank=True, verbose_name='Ghi chú')),
                ('order', models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, related_name='invoice', to='orders.order', verbose_name='Đơn hàng')),
            ],
            options={
                'verbose_name': 'hóa đơn',
                'verbose_name_plural': 'hóa đơn',
                'ordering': ['-issued_at'],
            },
        ),
    ]
