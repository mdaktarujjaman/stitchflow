from django.contrib import admin

from .models import Factory


@admin.register(Factory)
class FactoryAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "short_code",
        "country",
        "specialty",
        "workers_count",
        "rating",
        "status",
    )
    list_filter = ("status", "specialty", "country", "has_bsci")
    search_fields = ("name", "short_code", "contact_person", "city")