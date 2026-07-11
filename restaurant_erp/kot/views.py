from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import KOT
from .forms import KOTForm

#  Dashboard View
@login_required
def kot_dashboard(request):
    kots = KOT.objects.all().order_by('-created_at')

    total_kots = kots.count()
    pending_kots = kots.filter(status="PENDING").count()
    preparing_kots = kots.filter(status="PREPARING").count()
    ready_kots = kots.filter(status="READY").count()

    return render(request, 'kot/dashboard.html', {
        'kots': kots,
        'total_kots': total_kots,
        'pending_kots': pending_kots,
        'preparing_kots': preparing_kots,
        'ready_kots': ready_kots,
    })

#  List Views
@login_required
def kot_list(request):
    kots = KOT.objects.all().order_by('-created_at')
    return render(request, 'kot/kot_list.html', {'kots': kots})

@login_required
def kot_pending_list(request):
    kots = KOT.objects.filter(status="PENDING").order_by('-created_at')
    return render(request, 'kot/kot_list.html', {'kots': kots})

@login_required
def kot_preparing_list(request):
    kots = KOT.objects.filter(status="PREPARING").order_by('-created_at')
    return render(request, 'kot/kot_list.html', {'kots': kots})

@login_required
def kot_ready_list(request):
    kots = KOT.objects.filter(status="READY").order_by('-created_at')
    return render(request, 'kot/kot_list.html', {'kots': kots})

#  Create View
@login_required
def kot_create(request):
    if request.method == "POST":
        form = KOTForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('kot_list')
    else:
        form = KOTForm()
    return render(request, 'kot/kot_form.html', {'form': form})

#  Update View
@login_required
def kot_update(request, pk):
    kot = get_object_or_404(KOT, pk=pk)
    if request.method == "POST":
        form = KOTForm(request.POST, instance=kot)
        if form.is_valid():
            form.save()
            return redirect('kot_list')
    else:
        form = KOTForm(instance=kot)
    return render(request, 'kot/kot_form.html', {'form': form})

#  Delete View
@login_required
def kot_delete(request, pk):
    kot = get_object_or_404(KOT, pk=pk)
    kot.delete()
    return redirect('kot_list')