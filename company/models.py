from django.db import models
from common.models import BaseModel
from technologies.models import Technology

# Create your models here.

# ok: choice values support validation and the company admin form.
employment_type_choices = [  # ok: model choices also provide admin form options.
    ("full_time", "Full Time"),
    ("part_time", "Part Time"),
    ("contract", "Contract"),
    ("internship", "Internship"),
    ("freelance", "Freelance"),
]


class Company(BaseModel):
    name = models.CharField(max_length=255, unique=True,)
    address = models.TextField(blank=True, null=True)
    logo = models.ImageField(upload_to="companies/logos/", blank=True, null=True)
    designation = models.CharField(max_length=255)
    employment_type = models.CharField(max_length=20, choices=employment_type_choices, default="full_time")  # ok: choices are also used by Django admin
    location = models.CharField(max_length=255, blank=True)
    website = models.URLField(blank=True)
    description = models.TextField(blank=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    technologies = models.ManyToManyField(
        Technology, blank=True, related_name="companies"
    )

    def __str__(self):
        return self.name


