from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import MenuCategory, MenuItem, Recipe
from .forms import MenuCategoryForm, MenuItemForm, RecipeForm

#  Dashboard View
@login_required
def menu_dashboard(request):
    categories = MenuCategory.objects.all()
    items = MenuItem.objects.all()

    # Category-wise grouping
    grouped_items = {}
    for category in categories:
        grouped_items[category.name] = items.filter(category=category)

    total_items = items.count()
    active_items = items.filter(is_available=True).count()
    inactive_items = items.filter(is_available=False).count()
    total_categories = categories.count()

    return render(request, 'menu/dashboard.html', {
        'grouped_items': grouped_items,
        'total_items': total_items,
        'active_items': active_items,
        'inactive_items': inactive_items,
        'total_categories': total_categories,
    })

#  Menu List (All Items)
@login_required
def menu_list(request):
    items = MenuItem.objects.all().order_by('-id')
    return render(request, 'menu/menu_list.html', {'items': items})

#  Active Items List
@login_required
def menu_active_list(request):
    items = MenuItem.objects.filter(is_available=True).order_by('-id')
    return render(request, 'menu/menu_list.html', {'items': items})

#  Inactive Items List
@login_required
def menu_inactive_list(request):
    items = MenuItem.objects.filter(is_available=False).order_by('-id')
    return render(request, 'menu/menu_list.html', {'items': items})

#  Menu Create
@login_required
def menu_create(request):
    if request.method == "POST":
        form = MenuItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm()
    return render(request, 'menu/menu_form.html', {'form': form})

#  Menu Update
@login_required
def menu_update(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    if request.method == "POST":
        form = MenuItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = MenuItemForm(instance=item)
    return render(request, 'menu/menu_form.html', {'form': form})

#  Menu Delete
@login_required
def menu_delete(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    item.delete()
    return redirect('menu_list')

#  Recipe Create
@login_required
def recipe_create(request):
    if request.method == "POST":
        form = RecipeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('menu_list')
    else:
        form = RecipeForm()
    return render(request, 'menu/recipe_form.html', {'form': form})

#  Recipe List
@login_required
def recipe_list(request):
    recipes = Recipe.objects.all().order_by('-id')
    return render(request, 'menu/recipe_list.html', {'recipes': recipes})