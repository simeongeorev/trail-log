from django.contrib import admin
from .models import Trail


@admin.register(Trail)
class TrailAdmin(admin.ModelAdmin):
    list_display = ('name', 'park', 'difficulty', 'distance_km', 'created_by')
    list_filter = ('difficulty', 'route_type', 'park')
    search_fields = ('name', 'start_point', 'end_point')
