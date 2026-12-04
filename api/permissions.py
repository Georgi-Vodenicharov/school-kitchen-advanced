from rest_framework import permissions


class IsOwnerOrKitchen(permissions.BasePermission):
    message = 'Можеш да виждаш само своите поръчки.'

    def has_object_permission(self, request, view, obj):
        return request.user.has_perm('orders.change_order') or obj.user == request.user
