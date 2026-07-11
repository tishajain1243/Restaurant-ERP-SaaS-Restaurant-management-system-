from django.urls import path
from .views import report_list, report_create, report_delete, reports_dashboard

urlpatterns = [
    path('', report_list, name='report_list'),
    path('new/', report_create, name='report_create'),
    path('<int:pk>/delete/', report_delete, name='report_delete'),

    #  Dashboard route
    path('reports_dashboard/', reports_dashboard, name='reports_dashboard'),
]