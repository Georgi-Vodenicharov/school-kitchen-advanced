from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


GROUPS = {
    'Ученици': [
        'add_order', 'view_order',
        'view_dish', 'view_category', 'view_allergen', 'view_dailymenu',
    ],
    'Кухня': [
        'add_dish', 'change_dish', 'delete_dish', 'view_dish',
        'add_category', 'change_category', 'delete_category', 'view_category',
        'add_allergen', 'change_allergen', 'delete_allergen', 'view_allergen',
        'add_dailymenu', 'change_dailymenu', 'delete_dailymenu', 'view_dailymenu',
        'view_order', 'change_order',
    ],
}


class Command(BaseCommand):
    help = 'Създава групите Ученици и Кухня и им задава правата.'

    def handle(self, *args, **options):
        for name, codenames in GROUPS.items():
            group, created = Group.objects.get_or_create(name=name)
            permissions = Permission.objects.filter(codename__in=codenames)
            group.permissions.set(permissions)
            self.stdout.write(f'{name}: {permissions.count()} права')