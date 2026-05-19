from rest_framework.permissions import BasePermission,SAFE_METHODS


class UserPermission(BasePermission):
    def has_permission(self, request, view):
        if request.user.is_authenticated and request.method in SAFE_METHODS and request.user.role == "admin":
            return True
        if request.user.role=="admin" or request.user.is_staff:
            return True
    def has_object_permission(self, request, view, obj):
        if request.user.is_authenticated and (request.user.is_staff or request.user.role == "admin"):
            if request.method in ("PATCH","DELETE"):
                return True
            return False
        return False