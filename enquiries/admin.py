from django.contrib import admin

from .models import Enquiry


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "company", "project_type", "created_at")
    list_filter = ("project_type", "created_at")
    search_fields = ("name", "email", "company", "message")
    readonly_fields = ("created_at", "updated_at")
