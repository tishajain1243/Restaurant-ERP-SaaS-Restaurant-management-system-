from django.urls import path
from .views import invoice_list, invoice_create, payment_create, billing_dashboard

urlpatterns = [
    path('', billing_dashboard, name='billing_dashboard'),   
    path('invoices/', invoice_list, name='invoice_list'),
    path('invoices/new/', invoice_create, name='invoice_create'),
    path('payments/new/', payment_create, name='payment_create'),
]