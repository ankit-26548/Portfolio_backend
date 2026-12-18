from django.contrib import admin

from .models import Company

# Register your models here.

@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "designation",
        "employment_type",
        "location",
        "website",
        "start_date",
        "end_date",
        "is_active",
    )
    list_filter = ("employment_type", "is_active")
    search_fields = ("name", "designation", "location", "website")
    filter_horizontal = ("technologies",)
