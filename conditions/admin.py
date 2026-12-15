from django.contrib import admin
from .models import ConditionReport, TrailReview


@admin.register(ConditionReport)
class ConditionReportAdmin(admin.ModelAdmin):
    list_display = ('trail', 'status', 'author', 'reported_at')
    list_filter = ('status',)


@admin.register(TrailReview)
class TrailReviewAdmin(admin.ModelAdmin):
    list_display = ('trail', 'rating', 'author', 'hiked_on')
    list_filter = ('rating',)