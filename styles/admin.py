from django.contrib import admin

from .models import Style


@admin.register(Style)
class StyleAdmin(admin.ModelAdmin):
    list_display = (
        "style_code",
        "description",
        "buyer",
        "factory",
        "garment_type",
        "status",
        "target_price",
    )
    list_filter = ("status", "garment_type", "buyer", "season")
    search_fields = ("style_code", "description", "buyer__name", "factory__name")