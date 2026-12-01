from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .models import Product


def product_list(request):
    products = Product.objects.all()
    return render(request, 'products/product_list.html', {'products': products})


def product_detail(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    return render(request, 'products/product_detail.html', {'product': product})


def cart_detail(request):
    cart = request.session.get('cart', {})
    if not isinstance(cart, dict):
        messages.error(request, 'Giỏ hàng không hợp lệ. Vui lòng thêm sản phẩm lại.')
        request.session['cart'] = {}
        cart = {}

    products = Product.objects.filter(pk__in=cart.keys())
    items = []
    total = 0
    for product in products:
        try:
            quantity = int(cart[str(product.pk)])
        except (KeyError, TypeError, ValueError):
            messages.error(request, 'Giỏ hàng có sản phẩm không hợp lệ.')
            continue
        if quantity < 1:
            messages.error(request, 'Số lượng sản phẩm trong giỏ hàng không hợp lệ.')
            continue
        line_total = product.price * quantity
        items.append({'product': product, 'quantity': quantity, 'line_total': line_total})
        total += line_total

    return render(
        request,
        'products/cart.html',
        {'items': items, 'total': total},
    )


@require_POST
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    try:
        quantity = int(request.POST.get('quantity', '1'))
    except (TypeError, ValueError):
        messages.error(request, 'Số lượng không hợp lệ.')
        return redirect('products:detail', product_id=product.pk)

    cart = request.session.get('cart', {})
    if not isinstance(cart, dict):
        messages.error(request, 'Giỏ hàng không hợp lệ. Vui lòng thử lại.')
        request.session['cart'] = {}
        return redirect('products:detail', product_id=product.pk)

    try:
        current_quantity = int(cart.get(str(product.pk), 0))
    except (TypeError, ValueError):
        messages.error(request, 'Giỏ hàng có số lượng không hợp lệ.')
        return redirect('products:detail', product_id=product.pk)

    if quantity < 1:
        messages.error(request, 'Số lượng phải lớn hơn 0.')
    elif current_quantity + quantity > product.quantity:
        messages.error(request, 'Số lượng yêu cầu vượt quá hàng hiện có.')
    else:
        cart[str(product.pk)] = current_quantity + quantity
        request.session['cart'] = cart
        messages.success(request, 'Đã thêm sản phẩm vào giỏ hàng.')
        return redirect('products:cart')

    return redirect('products:detail', product_id=product.pk)


@require_POST
def update_cart(request):
    try:
        product_id = int(request.POST.get('product_id', ''))
        quantity = int(request.POST.get('quantity', ''))
    except (TypeError, ValueError):
        messages.error(request, 'Thông tin cập nhật giỏ hàng không hợp lệ.')
        return redirect('products:cart')

    cart = request.session.get('cart', {})
    if not isinstance(cart, dict):
        messages.error(request, 'Giỏ hàng không hợp lệ. Vui lòng thử lại.')
        request.session['cart'] = {}
        return redirect('products:cart')

    product = get_object_or_404(Product, pk=product_id)
    if quantity < 0:
        messages.error(request, 'Số lượng không được là số âm.')
    elif quantity > product.quantity:
        messages.error(request, 'Số lượng yêu cầu vượt quá hàng hiện có.')
    elif quantity == 0:
        cart.pop(str(product.pk), None)
        request.session['cart'] = cart
        messages.success(request, 'Đã xóa sản phẩm khỏi giỏ hàng.')
    else:
        cart[str(product.pk)] = quantity
        request.session['cart'] = cart
        messages.success(request, 'Đã cập nhật giỏ hàng.')
    return redirect('products:cart')
