from django.db import models

from core.models import TimeStampedModel


class Factory(TimeStampedModel):
    """A manufacturing partner that produces garments for the buying house."""

    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        PROSPECT = "prospect", "Prospect"
        BLACKLISTED = "blacklisted", "Blacklisted"

    class Specialty(models.TextChoices):
        KNIT = "knit", "Knit"
        WOVEN = "woven", "Woven"
        DENIM = "denim", "Denim"
        SWEATER = "sweater", "Sweater"
        LINGERIE = "lingerie", "Lingerie"
        HOME_TEXTILE = "home_textile", "Home Textile"

    # Identity
    name = models.CharField(max_length=200, help_text="Factory legal name")
    short_code = models.CharField(
        max_length=10,
        unique=True,
        blank=True,
        help_text="Short code, e.g. 'AZF' for Azim Factory",
    )
    contact_person = models.CharField(max_length=150, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    whatsapp = models.CharField(max_length=30, blank=True)

    # Location
    country = models.CharField(max_length=100, blank=True)
    city = models.CharField(max_length=100, blank=True)
    address = models.TextField(blank=True)

    # Capacity
    number_of_lines = models.PositiveIntegerField(
        default=0,
        help_text="Number of production lines",
    )
    workers_count = models.PositiveIntegerField(
        default=0,
        help_text="Total number of workers",
    )

    # Capabilities
    specialty = models.CharField(
        max_length=20,
        choices=Specialty.choices,
        blank=True,
    )
    monthly_capacity = models.PositiveIntegerField(
        default=0,
        help_text="Pieces per month",
    )
    lead_time_days = models.PositiveIntegerField(
        default=0,
        help_text="Average production lead time in days",
    )

    # Compliance
    has_bsci = models.BooleanField(default=False, verbose_name="BSCI certified")
    has_wrap = models.BooleanField(default=False, verbose_name="WRAP certified")
    has_iso = models.BooleanField(default=False, verbose_name="ISO certified")

    # Business
    payment_terms = models.CharField(
        max_length=100,
        blank=True,
        help_text="e.g. 60 days LC at sight",
    )
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=0,
        help_text="Performance rating (0.00 - 5.00)",
    )
    status = models.CharField(
        max_length=11,
        choices=Status.choices,
        default=Status.ACTIVE,
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Factory"
        verbose_name_plural = "Factories"

    def __str__(self):
        return f"{self.name} ({self.country})"