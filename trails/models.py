from django.contrib.auth import get_user_model
from django.db import models

from parks.models import NationalPark, TrailFeature
from .validators import validate_positive_distance

UserModel = get_user_model()


class Trail(models.Model):
    DIFFICULTY_CHOICES = (
        ('easy', 'Easy'),
        ('moderate', 'Moderate'),
        ('hard', 'Hard'),
    )

    ROUTE_TYPE_CHOICES = (
        ('loop', 'Loop'),
        ('out_and_back', 'Out And Back'),
        ('point_to_point', 'Point to Point'),
    )

    name = models.CharField(max_length=120)
    distance_km = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[validate_positive_distance],
    )
    elevation_gain_m = models.PositiveIntegerField(default=0)
    elevation_loss_m = models.PositiveIntegerField(default=0)
    difficulty = models.CharField(max_length=20,
                                  choices=DIFFICULTY_CHOICES,
                                  default='moderate')
    route_type = models.CharField(max_length=20,
                                  choices=ROUTE_TYPE_CHOICES,
                                  default='loop')
    description = models.TextField(blank=True)
    trail_map = models.ImageField(upload_to='trails/', null=True, blank=True)

    start_point = models.CharField(max_length=120, blank=True, default='')
    end_point = models.CharField(max_length=120, blank=True, default='')

    park = models.ForeignKey(
        to=NationalPark,
        on_delete=models.CASCADE,
        related_name='trails',
    )
    created_by = models.ForeignKey(
        to=UserModel,
        on_delete=models.CASCADE,
        related_name='created_trails',
    )

    features = models.ManyToManyField(
        to=TrailFeature,
        related_name='trails',
        blank=True)
    saved_by = models.ManyToManyField(
        to=UserModel,
        related_name='saved_trails',
        blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name
