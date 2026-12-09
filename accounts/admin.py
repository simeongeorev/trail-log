from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

UserModel = get_user_model()


@admin.register(UserModel)
class TrailUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Trail Profile', {'fields': ('home_region', 'bio')}),
    )