from django.contrib import admin

from .models import Technology


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "role")
