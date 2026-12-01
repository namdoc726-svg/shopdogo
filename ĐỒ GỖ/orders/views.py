from decimal import Decimal

from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from customers.models import Customer
from products.models import Product
from .forms import CheckoutForm
from .models import Order, OrderItem


def _read_cart(request):
    raw_cart = request.session.get('cart', {})
    if not isinstance(raw_cart, dict):
        messages.error(request, 'Giỏ hàng không hợp lệ. Vui lòng thêm sản phẩm lại.')
        request.session['cart'] = {}
        return {}

    cart = {}
    for raw_product_id, raw_quantity in raw_cart.items():
        try:
            product_id = int(raw_product_id)
            quantity = int(raw_quantity)
        except (TypeError, ValueError):
            messages.error(request, 'Giỏ hàng có sản phẩm hoặc số lượng không hợp lệ.')
            continue
        if product_id < 1 or quantity < 1:
            messages.error(request, 'Giỏ hàng có số lượng không hợp lệ.')
            continue
        cart[product_id] = cart.get(product_id, 0) + quantity
    return cart


def _cart_summary(cart):
    products = Product.objects.in_bulk(cart.keys())
    items = []
    total = Decimal('0')
    for product_id, quantity in cart.items():
        product = products.get(product_id)
        if product is None:
            continue
        line_total = product.price * quantity
        items.append({'product': product, 'quantity': quantity, 'line_total': line_total})
        total += line_total
    return items, total


@require_http_methods(['GET', 'POST'])
def checkout(request):
    cart = _read_cart(request)
    if not cart:
        messages.info(request, 'Giỏ hàng của bạn đang trống.')
        return redirect('products:list')

    items, total = _cart_summary(cart)
    if not items:
        messages.error(request, 'Các sản phẩm trong giỏ hàng không còn tồn tại.')
        request.session['cart'] = {}
        return redirect('products:list')

    form = CheckoutForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        order = None
        stock_error = None
        with transaction.atomic():
            locked_products = Product.objects.select_for_update().filter(
                pk__in=cart.keys()
            ).order_by('pk')
            products_by_id = {product.pk: product for product in locked_products}
            if len(products_by_id) != len(cart):
                stock_error = 'Một sản phẩm trong giỏ hàng không còn tồn tại.'
            elif any(
                products_by_id[product_id].quantity < quantity
                for product_id, quantity in cart.items()
            ):
                stock_error = 'Số lượng tồn kho vừa thay đổi. Vui lòng kiểm tra lại giỏ hàng.'
            else:
                total = sum(
                    (
                        products_by_id[product_id].price * quantity
                        for product_id, quantity in cart.items()
                    ),
                    Decimal('0'),
                )
                customer = Customer.objects.create(
                    full_name=form.cleaned_data['full_name'],
                    phone=form.cleaned_data['phone'],
                    email=form.cleaned_data['email'],
                    address=form.cleaned_data['address'],
                )
                order = Order.objects.create(
                    customer=customer,
                    payment_method=form.cleaned_data['payment_method'],
                    notes=form.cleaned_data['notes'],
                    total_amount=total,
                )
                for product_id, quantity in cart.items():
                    product = products_by_id[product_id]
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        quantity=quantity,
                        unit_price=product.price,
                    )
                    product.quantity -= quantity
                    product.save(update_fields=['quantity'])

        if stock_error:
            form.add_error(None, stock_error)
        elif order is not None:
            request.session['cart'] = {}
            return redirect('orders:success', order_number=order.order_number)

    return render(
        request,
        'orders/checkout.html',
        {'form': form, 'items': items, 'total': total},
    )


def order_success(request, order_number):
    order = get_object_or_404(Order, order_number=order_number)
    return render(request, 'orders/success.html', {'order': order})
