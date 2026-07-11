from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Item
from .forms import ItemForm


#  Dashboard View
@login_required
def inventory_dashboard(request):
    items = Item.objects.all()
    total_items = items.count()                       
    total_stock = sum(item.stock for item in items)      
    low_stock_items = items.filter(stock__lte=5)         
    low_stock_count = low_stock_items.count()

    return render(request, "inventory/dashboard.html", {
        "total_items": total_items,
        "total_stock": total_stock,
        "low_stock": low_stock_count,
        "low_stock_items": low_stock_items,              
    })

#  List All Items
@login_required
def item_list(request):
    items = Item.objects.all().order_by("name")
    return render(request, "inventory/item_list.html", {
        "items": items,
        "title": "All Items"
    })

#  Low Stock Items
@login_required
def item_low_stock(request):
    items = Item.objects.filter(stock__lte=5).order_by("name")
    return render(request, "inventory/item_list.html", {
        "items": items,
        "title": "Low Stock Items"
    })

#  Create Item
@login_required
def item_create(request):
    if request.method == "POST":
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("item_list")
    else:
        form = ItemForm()
    return render(request, "inventory/item_form.html", {
        "form": form,
        "title": "Add New Item"
    })


#  Update Item
@login_required
def item_update(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == "POST":
        form = ItemForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect("item_list")
    else:
        form = ItemForm(instance=item)
    return render(request, "inventory/item_form.html", {
        "form": form,
        "title": "Update Item"
    })

#  Delete Item
@login_required
def item_delete(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.method == "POST":
        item.delete()
        return redirect("item_list")
    return render(request, "inventory/item_confirm_delete.html", {"item": item})

#  Reports Page (to fix NoReverseMatch)
@login_required
def inventory_report(request):
    items = Item.objects.all()
    return render(request, "inventory/inventory_report.html", {
        "items": items,
        "title": "Inventory Report"
    })