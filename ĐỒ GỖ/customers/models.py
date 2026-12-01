from django.db import models


class Customer(models.Model):
    full_name = models.CharField('Họ và tên', max_length=150)
    phone = models.CharField('Số điện thoại', max_length=20)
    email = models.EmailField('Email', blank=True)
    address = models.TextField('Địa chỉ', blank=True)
    notes = models.TextField('Ghi chú', blank=True)
    created_at = models.DateTimeField('Ngày tạo', auto_now_add=True)
    updated_at = models.DateTimeField('Cập nhật lần cuối', auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'khách hàng'
        verbose_name_plural = 'khách hàng'

    def __str__(self):
        return f'{self.full_name} ({self.phone})'
