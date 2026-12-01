from django.db import models
from uuid import uuid4


def generate_invoice_number():
    return f'HD-{uuid4().hex.upper()}'


class Invoice(models.Model):
    invoice_number = models.CharField(
        'Số hóa đơn',
        max_length=36,
        unique=True,
        default=generate_invoice_number,
    )
    order = models.OneToOneField(
        'orders.Order',
        on_delete=models.PROTECT,
        related_name='invoice',
        verbose_name='Đơn hàng',
    )
    issued_at = models.DateTimeField('Ngày lập', auto_now_add=True)
    notes = models.TextField('Ghi chú', blank=True)

    class Meta:
        ordering = ['-issued_at']
        verbose_name = 'hóa đơn'
        verbose_name_plural = 'hóa đơn'

    def __str__(self):
        return self.invoice_number
