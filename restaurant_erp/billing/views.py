from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Invoice, Payment
from .forms import InvoiceForm, PaymentForm

@login_required
def invoice_list(request):
    invoices = Invoice.objects.all().order_by('-date')
    return render(request, 'billing/invoice_list.html', {'invoices': invoices})

@login_required
def invoice_create(request):
    if request.method == "POST":
        form = InvoiceForm(request.POST)
        if form.is_valid():
            invoice = form.save(commit=False)
            invoice.created_by = request.user
            invoice.save()
            return redirect('invoice_list')
    else:
        form = InvoiceForm()
    return render(request, 'billing/invoice_form.html', {'form': form})

@login_required
def payment_create(request):
    if request.method == "POST":
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('invoice_list')
    else:
        form = PaymentForm()
    return render(request, 'billing/payment_form.html', {'form': form})

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def billing_dashboard(request):
    return render(request, "billing/dashboard.html")