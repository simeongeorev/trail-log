from django.contrib import admin
from .models import NationalPark, TrailFeature


@admin.register(NationalPark)
class NationalParkAdmin(admin.ModelAdmin):
    list_display = ('name', 'region', 'established_year')
    search_fields = ('name', 'region')


admin.site.register(TrailFeature)