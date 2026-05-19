from rest_framework.permissions import BasePermission , SAFE_METHODS


class ProductPermission(BasePermission):

    def has_permission(self, request, view):
        if request.user.is_authenticated and request.method in SAFE_METHODS:
            if request.user.role in ("admin","seller") or request.user.is_staff:
                return True
            return False
        if (request.user.is_authenticated) and (request.user.role in ("seller")):
            return True
        return False
    
    def has_object_permission(self, request, view, obj):
        if request.user.is_authenticated and (request.user.role in ("seller","admin") or request.user.is_staff):
            if request.method in ("PATCH","DELETE"):
                if request.user == obj.customer or (request.user.role=="admin" or request.user.is_staff):
                    return True
                return False
            return False
        return False
        
class CategoryPermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if user.is_authenticated and (user.is_staff or user.role in ("admin","seller")):
            return True
        return False
    def has_object_permission(self, request, view, obj):
        user = request.user
        if user.is_authenticated and (user.role=="admin" or user.is_staff):
            return True
        return False