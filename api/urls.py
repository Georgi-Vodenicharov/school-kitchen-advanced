from django.urls import path

from api import views

app_name = 'api'

urlpatterns = [
    path('dishes/', views.DishListAPIView.as_view(), name='dish-list'),
    path('menus/', views.DailyMenuListAPIView.as_view(), name='menu-list'),
    path('orders/', views.OrderListCreateAPIView.as_view(), name='order-list'),
    path('orders/<int:pk>/', views.OrderDetailAPIView.as_view(), name='order-detail'),
]

