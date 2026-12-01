from django.test import TestCase
from django.urls import reverse
from orders.models import Order
from .models import Product


class StorefrontTests(TestCase):
    def setUp(self):
        self.product = Product.objects.create(
            name='Bàn gỗ sồi',
            code='BAN-001',
            description='Bàn ăn gỗ sồi',
            price='2500000.00',
            quantity=5,
        )

    def test_product_pages_show_available_product(self):
        response = self.client.get(reverse('products:list'))
        self.assertContains(response, 'Bàn gỗ sồi')
        self.assertContains(response, '2.500.000 VNĐ')
        self.assertContains(response, 'ĐỒ GỖ THƠM SỨC')

        detail = self.client.get(
            reverse('products:detail', args=[self.product.pk])
        )
        self.assertContains(detail, 'Bàn ăn gỗ sồi')

    def test_checkout_creates_order_and_decreases_inventory(self):
        self.client.post(
            reverse('products:add_to_cart', args=[self.product.pk]),
            {'quantity': '2'},
        )

        response = self.client.post(
            reverse('orders:checkout'),
            {
                'full_name': 'Nguyễn An',
                'phone': '0900000000',
                'email': 'an@example.com',
                'address': 'Hà Nội',
                'payment_method': 'cash',
                'notes': '',
            },
        )

        self.assertEqual(response.status_code, 302)
        self.product.refresh_from_db()
        self.assertEqual(self.product.quantity, 3)
        self.assertEqual(self.product.order_items.count(), 1)
        order = Order.objects.get()
        self.assertEqual(order.total_amount, 5000000)
        self.assertEqual(order.items.get().unit_price, self.product.price)

    def test_checkout_rejects_quantity_when_stock_changed(self):
        self.client.post(
            reverse('products:add_to_cart', args=[self.product.pk]),
            {'quantity': '2'},
        )
        Product.objects.filter(pk=self.product.pk).update(quantity=1)

        response = self.client.post(
            reverse('orders:checkout'),
            {
                'full_name': 'Nguyễn An',
                'phone': '0900000000',
                'email': '',
                'address': 'Hà Nội',
                'payment_method': 'cash',
                'notes': '',
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Số lượng tồn kho vừa thay đổi')
        self.assertEqual(self.product.order_items.count(), 0)
