from django.contrib.auth.models import AbstractUser
from django.db import models
from accounts.manager import CustomUserManager

from common.models import TimeStampedModel


# Create your models here.
class User(AbstractUser, TimeStampedModel):
    username = None
    email = models.EmailField(max_length=255, unique=True)
    is_staff = models.BooleanField(default=False)
    objects = CustomUserManager()
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []