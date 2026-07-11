from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Employee
from .forms import EmployeeForm

#  Dashboard View
@login_required
def employees_dashboard(request):
    employees = Employee.objects.all()
    total_employees = employees.count()
    active_employees = employees.filter(is_active=True).count()
    inactive_employees = employees.filter(is_active=False).count()

    return render(request, 'employees/dashboard.html', {
        'employees': employees,
        'total_employees': total_employees,
        'active_employees': active_employees,
        'inactive_employees': inactive_employees,
    })

#  Employee List (All Employees)
@login_required
def employee_list(request):
    employees = Employee.objects.all().order_by('-id')
    return render(request, 'employees/employee_list.html', {'employees': employees})

#  Active Employees List
@login_required
def employee_active_list(request):
    employees = Employee.objects.filter(is_active=True).order_by('-id')
    return render(request, 'employees/employee_list.html', {'employees': employees})

#  Inactive Employees List
@login_required
def employee_inactive_list(request):
    employees = Employee.objects.filter(is_active=False).order_by('-id')
    return render(request, 'employees/employee_list.html', {'employees': employees})

#  Employee Create
@login_required
def employee_create(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()
    return render(request, 'employees/employee_form.html', {'form': form})

#  Employee Update
@login_required
def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == "POST":
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employees/employee_form.html', {'form': form})

#  Employee Delete
@login_required
def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    return redirect('employee_list')