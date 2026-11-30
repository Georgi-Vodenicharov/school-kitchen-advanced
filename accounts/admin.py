from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from accounts.models import SchoolUser


@admin.register(SchoolUser)
class SchoolUserAdmin(UserAdmin):
    list_display = ('username', 'first_name', 'last_name', 'class_group', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('Училище', {'fields': ('class_group',)}),
    )
