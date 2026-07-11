from django.db import models
from pos.models import Order

class KOT(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    table_number = models.CharField(max_length=10)
    status = models.CharField(
        max_length=20,
        choices=[('PENDING','Pending'),('PREPARING','Preparing'),('READY','Ready')],
        default='PENDING'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"KOT for Order {self.order.id} - {self.status}"