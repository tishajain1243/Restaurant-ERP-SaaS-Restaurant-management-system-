from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from dashboard import views as dashboard_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # ✅ Accounts app routes
    path('', include('accounts.urls')),   # login/logout/register अब accounts app से आएंगे

    # ✅ Integrated Apps
    path('pos/', include('pos.urls')),
    path('billing/', include('billing.urls')),
    path('inventory/', include('inventory.urls')),
    path('reports/', include('reports.urls')),
    path('employees/', include('employees.urls')),
    path('kot/', include('kot.urls')),
    path('menu/', include('menu.urls')),

    # ✅ Dashboards
    path('dashboard/admin_dashboard/', dashboard_views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/cashier_dashboard/', dashboard_views.cashier_dashboard, name='cashier_dashboard'),
    path('dashboard/manager_dashboard/', dashboard_views.manager_dashboard, name='manager_dashboard'),
    path('dashboard/pos_dashboard/', dashboard_views.pos_dashboard, name='pos_dashboard'),
    path('dashboard/staff_dashboard/', dashboard_views.staff_dashboard, name='staff_dashboard'),

    path('role_redirect/', dashboard_views.role_redirect, name='role_redirect'),
    path('', lambda request: redirect('login')),


]