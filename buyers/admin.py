from django.contrib import admin

from .models import Buyer


@admin.register(Buyer)
class BuyerAdmin(admin.ModelAdmin):
    list_display = ("name", "contact_person", "country", "status", "created_at")
    list_filter = ("status", "country")
    search_fields = ("name", "contact_person", "email", "phone")