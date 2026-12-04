from rest_framework import serializers

from common.validators import normalize_class_group, validate_not_past
from daily_menus.models import DailyMenu
from menu.models import Dish
from orders.models import Order


class DishSerializer(serializers.ModelSerializer):
    category = serializers.StringRelatedField()
    allergens = serializers.StringRelatedField(many=True)

    class Meta:
        model = Dish
        fields = ('id', 'name', 'category', 'allergens', 'price', 'weight_grams',
                  'calories', 'is_vegetarian', 'is_available')


class DailyMenuSerializer(serializers.ModelSerializer):
    dishes = DishSerializer(many=True, read_only=True)

    class Meta:
        model = DailyMenu
        fields = ('id', 'date', 'title', 'note', 'dishes')


class OrderSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    class_group = serializers.CharField(max_length=3)

    class Meta:
        model = Order
        fields = ('id', 'user', 'customer_name', 'class_group', 'daily_menu',
                      'status', 'total', 'is_paid', 'created_at')
        read_only_fields = ('status', 'total', 'is_paid', 'created_at')

    def validate_class_group(self, value):
        value = normalize_class_group(value)
        Order._meta.get_field('class_group').run_validators(value)
        return value

    def validate_daily_menu(self, value):
        validate_not_past(value.date)
        return value

