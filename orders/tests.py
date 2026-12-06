from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from daily_menus.models import DailyMenu
from menu.models import Category, Dish
from orders.models import Order, OrderItem

UserModel = get_user_model()


class OrderTestBase(TestCase):
    def setUp(self):
        self.user = UserModel.objects.create_user(username='student', password='Kuhnia2026!')
        category = Category.objects.create(name='Основни')
        self.dish = Dish.objects.create(
            name='Мусака', category=category, price=Decimal('3.50'), weight_grams=400,
        )
        self.menu = DailyMenu.objects.create(date=timezone.localdate() + timedelta(days=1))
        self.menu.dishes.add(self.dish)
        self.order = Order.objects.create(
            user=self.user, customer_name='Петър Петров', class_group='9А', daily_menu=self.menu,
        )


class OrderModelTests(OrderTestBase):
    def test_total_sums_order_items(self):
        OrderItem.objects.create(order=self.order, dish=self.dish, quantity=2)
        self.assertEqual(self.order.total, Decimal('7.00'))

    def test_new_unpaid_order_can_be_edited(self):
        self.assertTrue(self.order.can_be_edited)

    def test_mark_paid_empty_order_raises_error(self):
        with self.assertRaises(ValueError):
            self.order.mark_paid('cash')

    def test_paid_order_cannot_be_edited(self):
        OrderItem.objects.create(order=self.order, dish=self.dish, quantity=1)
        self.order.mark_paid('card')
        self.assertTrue(self.order.is_paid)
        self.assertFalse(self.order.can_be_edited)


class OrderAccessTests(OrderTestBase):
    def setUp(self):
        super().setUp()
        self.other = UserModel.objects.create_user(username='other', password='Kuhnia2026!')

    def test_anonymous_user_is_redirected_to_login(self):
        response = self.client.get(reverse('orders:list'))
        self.assertEqual(response.status_code, 302)

    def test_owner_can_open_own_order(self):
        self.client.login(username='student', password='Kuhnia2026!')
        response = self.client.get(reverse('orders:detail', kwargs={'pk': self.order.pk}))
        self.assertEqual(response.status_code, 200)

    def test_other_student_gets_404_on_foreign_order(self):
        self.client.login(username='other', password='Kuhnia2026!')
        response = self.client.get(reverse('orders:detail', kwargs={'pk': self.order.pk}))
        self.assertEqual(response.status_code, 404)

    def test_other_student_cannot_pay_foreign_order(self):
        self.client.login(username='other', password='Kuhnia2026!')
        response = self.client.get(reverse('orders:pay', kwargs={'pk': self.order.pk}))
        self.assertEqual(response.status_code, 403)

    def test_student_cannot_open_kitchen_board(self):
        self.client.login(username='other', password='Kuhnia2026!')
        response = self.client.get(reverse('orders:kitchen'))
        self.assertEqual(response.status_code, 403)



