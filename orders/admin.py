from django.contrib import admin
from django.utils.html import format_html

from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "po_number",
        "style",
        "quantity",
        "order_value_display",
        "delivery_date",
        "status",
        "payment_status",
    )
    list_filter = ("status", "payment_status", "currency")
    search_fields = ("po_number", "style__style_code", "style__buyer__name")
    date_hierarchy = "delivery_date"

    @admin.display(description="Order Value")
    def order_value_display(self, obj):
        # Format in Python first (Decimal supports :,.2f), then pass a plain string
        value = f"{obj.currency} {obj.order_value:,.2f}"
        return format_html("<strong>{}</strong>", value)