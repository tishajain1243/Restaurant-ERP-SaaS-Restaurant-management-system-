from django.urls import path
from . import views

urlpatterns = [
    path('', views.kot_dashboard, name='kot_dashboard'),
    path('list/', views.kot_list, name='kot_list'),
    path('list/pending/', views.kot_pending_list, name='kot_pending_list'),
    path('list/preparing/', views.kot_preparing_list, name='kot_preparing_list'),
    path('list/ready/', views.kot_ready_list, name='kot_ready_list'),
    path('create/', views.kot_create, name='kot_create'),
    path('<int:pk>/update/', views.kot_update, name='kot_update'),
    path('<int:pk>/delete/', views.kot_delete, name='kot_delete'),
]