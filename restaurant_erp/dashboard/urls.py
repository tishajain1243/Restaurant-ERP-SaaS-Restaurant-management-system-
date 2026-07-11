from django.urls import path
from . import views

urlpatterns = [
    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('cashier_dashboard/', views.cashier_dashboard, name='cashier_dashboard'),
    path('manager_dashboard/', views.manager_dashboard, name='manager_dashboard'),
    path('pos_dashboard/', views.pos_dashboard, name='pos_dashboard'),
]