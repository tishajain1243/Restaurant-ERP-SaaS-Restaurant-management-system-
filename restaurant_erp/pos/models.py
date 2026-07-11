from django.db import models
from django.conf import settings

ORDER_TYPES = [
    ('DINEIN', 'Dine-In'),
    ('TAKEAWAY', 'Takeaway'),
    ('DELIVERY', 'Delivery'),
]

class Table(models.Model):
    number = models.PositiveIntegerField(unique=True)
    seats = models.PositiveIntegerField(default=4)
    is_occupied = models.BooleanField(default=False)

    def __str__(self):
        return f"Table {self.number} (Seats: {self.seats})"


class Order(models.Model):
    customer_name = models.CharField(max_length=100)
    order_type = models.CharField(max_length=10, choices=ORDER_TYPES)

    #  Table required only for Dine-In
    table = models.ForeignKey(Table, on_delete=models.SET_NULL, null=True, blank=True)

    #  ManyToMany relation with MenuItem (safe string reference)
    items = models.ManyToManyField("menu.MenuItem", blank=True, related_name="orders")

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return f"Order {self.id} - {self.customer_name} ({self.order_type})"

    #  Business Logic Helpers
    def requires_table(self):
        """Check if table is required for this order"""
        return self.order_type == 'DINEIN'

    def item_count(self):
        """Return total number of items in the order"""
        return self.items.count()

    def calculate_total(self):
        """Auto-calculate total amount from items"""
        return sum(item.price for item in self.items.all())

    def update_total(self):
        """Update and save total_amount automatically"""
        self.total_amount = self.calculate_total()
        self.save()