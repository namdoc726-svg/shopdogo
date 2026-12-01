# Được Django 5.2.19 tạo vào ngày 2026-12-01 15:21.

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('orders', '0001_initial'),
    ]

    operations = [
        migrations.AlterField(
            model_name='order',
            name='total_amount',
            field=models.DecimalField(decimal_places=0, default=0, max_digits=15, verbose_name='Tổng tiền (VNĐ)'),
        ),
        migrations.AlterField(
            model_name='orderitem',
            name='unit_price',
            field=models.DecimalField(decimal_places=0, max_digits=15, verbose_name='Đơn giá tại thời điểm đặt (VNĐ)'),
        ),
    ]
