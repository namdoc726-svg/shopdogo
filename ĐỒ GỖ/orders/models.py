from django.db import models
from uuid import uuid4


def generate_order_number():
    return f'DH-{uuid4().hex.upper()}'


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Chờ xác nhận'
        CONFIRMED = 'confirmed', 'Đã xác nhận'
        SHIPPING = 'shipping', 'Đang giao'
        COMPLETED = 'completed', 'Hoàn thành'
        CANCELLED = 'cancelled', 'Đã hủy'

    class PaymentMethod(models.TextChoices):
        CASH = 'cash', 'Tiền mặt khi nhận hàng'
        BANK_TRANSFER = 'bank_transfer', 'Chuyển khoản'

    class PaymentStatus(models.TextChoices):
        UNPAID = 'unpaid', 'Chưa thanh toán'
        PAID = 'paid', 'Đã thanh toán'
        REFUNDED = 'refunded', 'Đã hoàn tiền'

    order_number = models.CharField(
        'Mã đơn hàng', max_length=36, unique=True, default=generate_order_number
    )
    customer = models.ForeignKey(
        'customers.Customer',
        on_delete=models.PROTECT,
        related_name='orders',
        verbose_name='Khách hàng',
    )
    status = models.CharField(
        'Trạng thái',
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )
    payment_method = models.CharField(
        'Phương thức thanh toán',
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.CASH,
    )
    payment_status = models.CharField(
        'Trạng thái thanh toán',
        max_length=20,
        choices=PaymentStatus.choices,
        default=PaymentStatus.UNPAID,
    )
    total_amount = models.DecimalField(
        'Tổng tiền (VNĐ)', max_digits=15, decimal_places=0, default=0
    )
    created_at = models.DateTimeField('Ngày đặt', auto_now_add=True)
    updated_at = models.DateTimeField('Cập nhật lần cuối', auto_now=True)
    notes = models.TextField('Ghi chú', blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'đơn hàng'
        verbose_name_plural = 'đơn hàng'

    def __str__(self):
        return self.order_number


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
        verbose_name='Đơn hàng',
    )
    product = models.ForeignKey(
        'products.Product',
        on_delete=models.PROTECT,
        related_name='order_items',
        verbose_name='Sản phẩm',
    )
    quantity = models.PositiveIntegerField('Số lượng')
    unit_price = models.DecimalField(
        'Đơn giá tại thời điểm đặt (VNĐ)', max_digits=15, decimal_places=0
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['order', 'product'],
                name='unique_product_per_order',
            ),
        ]
        verbose_name = 'sản phẩm trong đơn'
        verbose_name_plural = 'sản phẩm trong đơn'

    def __str__(self):
        return f'{self.product.name} × {self.quantity}'

    @property
    def line_total(self):
        return self.quantity * self.unit_price
