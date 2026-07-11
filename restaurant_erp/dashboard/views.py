from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required
def admin_dashboard(request):
    return render(request, 'dashboard/admin_dashboard.html')

@login_required
def manager_dashboard(request):
    return render(request, 'dashboard/manager_dashboard.html')

@login_required
def staff_dashboard(request):
    return render(request, 'dashboard/staff_dashboard.html')

@login_required
def cashier_dashboard(request):
    return render(request, 'dashboard/cashier_dashboard.html')

@login_required
def pos_dashboard(request):
    return render(request, 'dashboard/pos_dashboard.html')


@login_required
def role_redirect(request):
    role = request.user.role   
    if role == "Admin":
        return redirect('admin_dashboard')
    elif role == "Manager":
        return redirect('manager_dashboard')
    elif role == "Staff":
        return redirect('staff_dashboard')
    elif role == "Cashier":
        return redirect('cashier_dashboard')
    else:
        return redirect('login')