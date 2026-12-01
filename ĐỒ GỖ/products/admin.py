from django.contrib import admin
from .templatetags.shop_extras import vnd
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'price_vnd', 'quantity', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'code', 'description')
    ordering = ('name',)

    @admin.display(description='Giá bán (VNĐ)', ordering='price')
    def price_vnd(self, obj):
        return vnd(obj.price)
