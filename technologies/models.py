from django.db import models

from common.models import BaseModel


class Technology(BaseModel):
    name = models.CharField(max_length=100, unique=True)
    logo = models.ImageField(upload_to="technologies/logos/", blank=True, null=True)
    role = models.CharField(max_length=255, blank=True)
    description = models.TextField(blank=True)
    color = models.CharField(max_length=7, blank=True)

    def __str__(self):
        return self.name
