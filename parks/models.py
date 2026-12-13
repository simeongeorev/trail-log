from django.core.validators import MinValueValidator
from django.db import models


class TrailFeature(models.Model):
    name = models.CharField(max_length=50, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class NationalPark(models.Model):
    name = models.CharField(max_length=120, unique=True)
    region = models.CharField(max_length=100)
    established_year = models.PositiveIntegerField(
        validators=[MinValueValidator(1800)],
        null=True,
        blank=True,
    )
    area_sq_km = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField(blank=True)
    cover_image = models.ImageField(upload_to='parks/', null=True, blank=True)

    # TODO: add a slug field later if URLs look ugly

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.region})"
