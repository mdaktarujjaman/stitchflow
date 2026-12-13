from django.db import models
from django.utils import timezone

from core.models import TimeStampedModel
from styles.models import Style


class Order(TimeStampedModel):
    """A purchase order placed by a buyer for a specific style."""

    class Status(models.TextChoices):
        CONFIRMED = "confirmed", "Confirmed"
        IN_PRODUCTION = "in_production", "In Production"
        QUALITY_CHECK = "quality_check", "Quality Check"
        SHIPPED = "shipped", "Shipped"
        DELIVERED = "delivered", "Delivered"
        CANCELLED = "cancelled", "Cancelled"

    class PaymentStatus(models.TextChoices):
        PENDING = "pending", "Pending"
        PARTIAL = "partial", "Partial"
        PAID = "paid", "Paid"
        OVERDUE = "overdue", "Overdue"

    style = models.ForeignKey(
        Style,
        on_delete=models.PROTECT,
        related_name="orders",
    )
    po_number = models.CharField(max_length=50, unique=True, help_text="Buyer PO number")
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default="USD")

    order_date = models.DateField()
    delivery_date = models.DateField()
    shipped_date = models.DateField(null=True, blank=True)

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.CONFIRMED)
    payment_status = models.CharField(
        max_length=10,
        choices=PaymentStatus.choices,
        default=PaymentStatus.PENDING,
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-order_date"]
        verbose_name = "Order"
        verbose_name_plural = "Orders"

    def __str__(self):
        return f"{self.po_number} - {self.style.style_code}"

    @property
    def order_value(self):
        """Total value = quantity * unit price. Not stored, calculated on the fly."""
        return self.quantity * self.unit_price

    @property
    def is_overdue(self):
        """True if delivery date has passed and order is not yet delivered."""
        if self.status in (self.Status.DELIVERED, self.Status.CANCELLED):
            return False
        return self.delivery_date < timezone.now().date()