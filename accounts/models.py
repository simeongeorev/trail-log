from django.contrib.auth.models import AbstractUser
from django.db import models

class TrailUser(AbstractUser):
    home_region = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)