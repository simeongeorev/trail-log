from django.contrib.auth import get_user_model
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from trails.models import Trail

UserModel = get_user_model()


class ConditionReport(models.Model):
    STATUS_CHOICES = (
        ('open', 'Open'),
        ('caution', 'Caution'),
        ('closed', 'Closed'),
    )

    trail = models.ForeignKey(
        Trail,
        on_delete=models.CASCADE,
        related_name='condition_reports',
    )
    author = models.ForeignKey(
        UserModel,
        on_delete=models.CASCADE,
        related_name='condition_reports',
    )
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='open')
    notes = models.TextField()
    photo = models.ImageField(upload_to='conditions/', null=True, blank=True)
    reported_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-reported_at']

    def __str__(self):
        return f"{self.trail.name} - {self.get_status_display()}"


class TrailReview(models.Model):
    trail = models.ForeignKey(
        Trail,
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    author = models.ForeignKey(
        UserModel,
        on_delete=models.CASCADE,
        related_name='trail_reviews',
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField()
    hiked_on = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.trail.name} ({self.rating}/5)"