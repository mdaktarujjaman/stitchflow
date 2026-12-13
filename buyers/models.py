from django.db import models

from core.models import TimeStampedModel


class Buyer(TimeStampedModel):
    """A brand or retailer that places orders with the buying house."""

    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        PROSPECT = "prospect", "Prospect"
        INACTIVE = "inactive", "Inactive"

    # Identity
    name = models.CharField(max_length=200, help_text="Brand or company name")
    contact_person = models.CharField(max_length=150, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    whatsapp = models.CharField(max_length=30, blank=True)
    country = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)

    # Business terms
    currency = models.CharField(
        max_length=3,
        default="USD",
        help_text="ISO code, e.g. USD, EUR, BDT",
    )
    payment_terms = models.CharField(
        max_length=100,
        blank=True,
        help_text="e.g. 30% advance, 70% against B/L copy",
    )
    commission_pct = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        help_text="Buying house commission percentage",
    )

    # Lifecycle
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.ACTIVE,
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Buyer"
        verbose_name_plural = "Buyers"

    def __str__(self):
        return self.name