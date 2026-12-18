from uuid import uuid4

from django.db import models


class TimeStampedModel(models.Model):  # ok: shared abstract timestamp base for project models
    created_at = models.DateTimeField(auto_now_add=True, editable=False)  # ok: canonical shared creation timestamp
    updated_at = models.DateTimeField(auto_now=True)  # ok: canonical shared update timestamp

    class Meta:
        abstract = True


class BaseModel(TimeStampedModel):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    is_active = models.BooleanField(default=True, db_index=True)  # ok: common active-only queryset filter

    class Meta:
        abstract = True
        ordering = ("-created_at",)  # ok: consistent default ordering for timestamped records
