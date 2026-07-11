from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Order
from .forms import OrderForm

#  Orders List
@login_required
def order_list(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'pos/order_list.html', {'orders': orders})

@login_required
def order_create(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.created_by = request.user
            order.save()
            form.save_m2m()
            return redirect("staff_dashboard")
    else:
        form = OrderForm()
    return render(request, "pos/order_form.html", {"form": form})


#  POS Dashboard (Manager/Admin view)
@login_required
def pos_dashboard(request):
    total_orders = Order.objects.count()
    latest_order = Order.objects.order_by('-created_at').first()

    context = {
        "total_orders": total_orders,
        "latest_order": latest_order,
    }
    return render(request, "pos/pos_dashboard.html", context)

#  Staff Dashboard
@login_required
def staff_dashboard(request):
    return render(request, "pos/staff_dashboard.html", {
        "orders": Order.objects.all().order_by('-created_at')
    })

#  Role-based redirect (optional helper)
@login_required
def role_redirect(request):
    if hasattr(request.user, "role"):
        if request.user.role == "Staff":
            return redirect("staff_dashboard")
        else:
            return redirect("pos_dashboard")
    return redirect("pos_dashboard")