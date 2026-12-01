from django import forms
from customers.models import Customer
from .models import Order


class CheckoutForm(forms.Form):
    full_name = forms.CharField(label='Họ và tên', max_length=150)
    phone = forms.CharField(label='Số điện thoại', max_length=20)
    email = forms.EmailField(label='Email', required=False)
    address = forms.CharField(label='Địa chỉ nhận hàng', widget=forms.Textarea(attrs={'rows': 3}))
    payment_method = forms.ChoiceField(
        label='Phương thức thanh toán',
        choices=Order.PaymentMethod.choices,
    )
    notes = forms.CharField(
        label='Ghi chú đơn hàng',
        required=False,
        widget=forms.Textarea(attrs={'rows': 3}),
    )

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()
        if not phone:
            raise forms.ValidationError('Vui lòng nhập số điện thoại.')
        return phone

    def save_customer(self):
        return Customer.objects.create(
            full_name=self.cleaned_data['full_name'],
            phone=self.cleaned_data['phone'],
            email=self.cleaned_data['email'],
            address=self.cleaned_data['address'],
        )
