from django.db import models

from common.models import TimeStampedModel


PROJECT_TYPE_CHOICES = [
    ("Website or web app", "Website or web app"),
    ("API or backend", "API or backend"),
    ("Product engineering", "Product engineering"),
    ("Something else", "Something else"),
]


class Enquiry(TimeStampedModel):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    company = models.CharField(max_length=255, blank=True)
    project_type = models.CharField(max_length=100, choices=PROJECT_TYPE_CHOICES)  # ok: expose choices in Django admin as well as API validation
    message = models.TextField()

    class Meta:
        ordering = ("-created_at",)  # ok: show newest leads first in Django admin
        verbose_name_plural = "enquiries"

    def __str__(self):
        return f"{self.name} — {self.project_type}"
