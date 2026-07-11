from django.db import models
from django.utils import timezone

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=15)
    role = models.CharField(max_length=50)
    joined_date = models.DateField(default=timezone.now)  # ✅ default value added
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name