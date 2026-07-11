from django.urls import path
from .views import order_list, order_create, pos_dashboard, staff_dashboard

urlpatterns = [
    # Root → POS Dashboard
    path('', pos_dashboard, name='pos_home'),

    # Staff Dashboard → /pos/dashboard/staff_dashboard/
    path('dashboard/staff_dashboard/', staff_dashboard, name='staff_dashboard'),

    # Orders
    path('orders/', order_list, name='order_list'),
    path('orders/new/', order_create, name='order_create'),

    # Manager/Admin Dashboard
    path('dashboard/pos_dashboard/', pos_dashboard, name='pos_dashboard'),
]