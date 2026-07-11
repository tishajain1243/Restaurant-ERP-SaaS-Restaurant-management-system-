from django.urls import path
from . import views

urlpatterns = [
    path('', views.menu_dashboard, name='menu_dashboard'),
    path('list/', views.menu_list, name='menu_list'),
    path('list/active/', views.menu_active_list, name='menu_active_list'),
    path('list/inactive/', views.menu_inactive_list, name='menu_inactive_list'),
    path('new/', views.menu_create, name='menu_create'),
    path('<int:pk>/update/', views.menu_update, name='menu_update'),
    path('<int:pk>/delete/', views.menu_delete, name='menu_delete'),
    path('recipes/', views.recipe_list, name='recipe_list'),
    path('recipes/new/', views.recipe_create, name='recipe_create'),
]