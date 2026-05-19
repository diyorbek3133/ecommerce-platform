from rest_framework.permissions import BasePermission,SAFE_METHODS


class ProductPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_authenticated and request.method in SAFE_METHODS and request.user.role == "customer":
            return True
        return False
    
class CartItemPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_authenticated and request.user.role == "customer":
            return True
        return False
    def has_object_permission(self, request, view, obj):
        return (
            request.user.is_authenticated and
            request.user.role == "customer" and
            request.user == obj.cart.owner
        )        