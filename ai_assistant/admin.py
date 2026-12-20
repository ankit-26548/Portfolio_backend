from django.contrib import admin

from .models import KnowledgeChunk


@admin.register(KnowledgeChunk)
class KnowledgeChunkAdmin(admin.ModelAdmin):
    list_display = ("chunk_key", "topic", "visibility", "source", "is_active")
    list_filter = ("topic", "visibility", "is_active")
    search_fields = ("chunk_key", "text", "source")
