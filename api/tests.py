from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APITestCase

from daily_menus.models import DailyMenu
from menu.models import Category, Dish
from orders.models import Order

UserModel = get_user_model()


class ApiTests(APITestCase):
    def setUp(self):
        self.owner = UserModel.objects.create_user(username='student', password='Kuhnia2026!')
        self.other = UserModel.objects.create_user(username='other', password='Kuhnia2026!')
        category = Category.objects.create(name='Основни')
        dish = Dish.objects.create(name='Мусака', category=category, price=Decimal('3.50'), weight_grams=400)
        self.menu = DailyMenu.objects.create(date=timezone.localdate() + timedelta(days=1))
        self.menu.dishes.add(dish)
        self.order = Order.objects.create(
            user=self.owner, customer_name='Петър Петров', class_group='9А', daily_menu=self.menu,
        )

    def test_dish_list_is_public(self):
        response = self.client.get(reverse('api:dish-list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_order_list_requires_login(self):
        response = self.client.get(reverse('api:order-list'))
        self.assertEqual(response.status_code, 403)

    def test_user_sees_only_own_orders(self):
        self.client.force_authenticate(user=self.other)
        response = self.client.get(reverse('api:order-list'))
        self.assertEqual(len(response.data), 0)

    def test_other_user_cannot_view_foreign_order(self):
        self.client.force_authenticate(user=self.other)
        response = self.client.get(reverse('api:order-detail', kwargs={'pk': self.order.pk}))
        self.assertEqual(response.status_code, 403)

    def test_create_order_assigns_user_and_normalizes_class(self):
        self.client.force_authenticate(user=self.owner)
        response = self.client.post(reverse('api:order-list'), {
            'customer_name': 'Мария Иванова',
            'class_group': '10b',
            'daily_menu': self.menu.pk,
        })
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data['user'], 'student')
        self.assertEqual(response.data['class_group'], '10В')

