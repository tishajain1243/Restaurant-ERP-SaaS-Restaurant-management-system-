from django.urls import path
from . import views

urlpatterns = [
    path('', views.inventory_dashboard, name='inventory_dashboard'),   
    path('items/', views.item_list, name='item_list'),
    path('items/low/', views.item_low_stock, name='item_low_stock'),
    path('items/create/', views.item_create, name='item_create'),
    path('items/<int:pk>/update/', views.item_update, name='item_update'),
    path('items/<int:pk>/delete/', views.item_delete, name='item_delete'),
    path('report/', views.inventory_report, name='inventory_report'),  
]