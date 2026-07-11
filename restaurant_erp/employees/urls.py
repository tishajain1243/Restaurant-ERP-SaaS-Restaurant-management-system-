from django.urls import path
from . import views

urlpatterns = [
    path('', views.employees_dashboard, name='employees_dashboard'),
    path('list/', views.employee_list, name='employee_list'),
    path('list/active/', views.employee_active_list, name='employee_active_list'),
    path('list/inactive/', views.employee_inactive_list, name='employee_inactive_list'),
    path('create/', views.employee_create, name='employee_create'),
    path('<int:pk>/update/', views.employee_update, name='employee_update'),
    path('<int:pk>/delete/', views.employee_delete, name='employee_delete'),
]