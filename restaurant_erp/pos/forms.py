from django import forms
from .models import Order, Table
from menu.models import MenuItem

class OrderForm(forms.ModelForm):
    #  Items field override (multi-select box)
    items = forms.ModelMultipleChoiceField(
        queryset=MenuItem.objects.all(),
        widget=forms.SelectMultiple(attrs={
            'class': 'form-control item-select',
            'size': '6'
        }),
        required=False
    )

    #  Table field override (dropdown with DB tables)
    table = forms.ModelChoiceField(
        queryset=Table.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )

    class Meta:
        model = Order
        fields = ['customer_name', 'order_type', 'table', 'items', 'total_amount']

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter customer name'
            }),
            'order_type': forms.Select(attrs={
                'class': 'form-control'
            }),
            'total_amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter total amount'
            }),
        }