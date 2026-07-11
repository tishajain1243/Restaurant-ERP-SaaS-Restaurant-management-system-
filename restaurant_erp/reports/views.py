from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Report
from .forms import ReportForm

#  Reports List with Charts
@login_required
def report_list(request):
    reports = Report.objects.all().order_by('-created_at')

    # Example chart data (later dynamic)
    daily_data = [12, 19, 3, 5, 2, 3, 7]
    weekly_data = [200, 450, 300, 600]
    monthly_data = [120, 90, 150, 80, 200]

    return render(request, 'reports/report_list.html', {
        'reports': reports,
        'daily_data': daily_data,
        'weekly_data': weekly_data,
        'monthly_data': monthly_data,
    })

#  Create Report
@login_required
def report_create(request):
    if request.method == "POST":
        form = ReportForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('report_list')
    else:
        form = ReportForm()
    return render(request, 'reports/report_form.html', {'form': form})

#  Delete Report
@login_required
def report_delete(request, pk):
    report = get_object_or_404(Report, pk=pk)
    report.delete()
    return redirect('report_list')

#  Reports Dashboard (new)
@login_required
def reports_dashboard(request):
    return render(request, 'reports/reports_dashboard.html')