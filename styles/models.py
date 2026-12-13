from django.db import models

from buyers.models import Buyer
from core.models import TimeStampedModel
from factories.models import Factory


class Style(TimeStampedModel):
    """A specific garment design that a buyer orders from a factory."""

    class GarmentType(models.TextChoices):
        TSHIRT = "tshirt", "T-Shirt"
        POLO = "polo", "Polo Shirt"
        SHIRT = "shirt", "Shirt"
        HOODIE = "hoodie", "Hoodie"
        TROUSERS = "trousers", "Trousers"
        DRESS = "dress", "Dress"
        JACKET = "jacket", "Jacket"

    class Status(models.TextChoices):
        DEVELOPMENT = "development", "In Development"
        APPROVED = "approved", "Approved"
        IN_PRODUCTION = "in_production", "In Production"
        COMPLETED = "completed", "Completed"
        CANCELLED = "cancelled", "Cancelled"

    # The two ForeignKeys - THIS IS THE MAGIC
    buyer = models.ForeignKey(
        Buyer,
        on_delete=models.PROTECT,
        related_name="styles",
    )
    factory = models.ForeignKey(
        Factory,
        on_delete=models.PROTECT,
        related_name="styles",
        null=True,
        blank=True,
        help_text="Factory can be assigned later",
    )

    # Style identity
    style_code = models.CharField(
        max_length=50,
        unique=True,
        help_text="e.g. ZR-POLO-NAVY-001",
    )
    description = models.CharField(max_length=300)
    garment_type = models.CharField(max_length=20, choices=GarmentType.choices)
    season = models.CharField(max_length=30, blank=True, help_text="e.g. SS26, FW26")

    # Pricing
    target_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currency = models.CharField(max_length=3, default="USD")

    # Tech pack stored as JSON - flexible structure
    tech_pack = models.JSONField(
        default=dict,
        blank=True,
        help_text="Measurements, BOM, artwork refs",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.DEVELOPMENT,
    )
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Style"
        verbose_name_plural = "Styles"

    def __str__(self):
        return f"{self.style_code} - {self.description}"