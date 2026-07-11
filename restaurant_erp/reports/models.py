from django.db import models

class Report(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    report_type = models.CharField(max_length=50, choices=[
        ('SALES','Sales'),
        ('INVENTORY','Inventory'),
        ('BILLING','Billing'),
        ('CUSTOM','Custom')
    ])

    def __str__(self):
        return f"{self.title} ({self.report_type})"