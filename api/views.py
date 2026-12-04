from rest_framework import generics, permissions

from api.permissions import IsOwnerOrKitchen
from api.serializers import DailyMenuSerializer, DishSerializer, OrderSerializer
from daily_menus.models import DailyMenu
from menu.models import Dish
from orders.models import Order


class DishListAPIView(generics.ListAPIView):
    queryset = Dish.objects.select_related('category').prefetch_related('allergens')
    serializer_class = DishSerializer
    permission_classes = [permissions.AllowAny]


class DailyMenuListAPIView(generics.ListAPIView):
    queryset = DailyMenu.objects.prefetch_related('dishes')
    serializer_class = DailyMenuSerializer
    permission_classes = [permissions.AllowAny]


class OrderListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Order.objects.all()
        if not self.request.user.has_perm('orders.change_order'):
            queryset = queryset.filter(user=self.request.user)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class OrderDetailAPIView(generics.RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrKitchen]

