from rest_framework.permissions import BasePermission,SAFE_METHODS


class OrderPermission(BasePermission):
    def has_permission(self, request, view):
        user =request.user 
        method = request.method
        return (
            (user.is_authenticated and (user.role == "customer" or method in SAFE_METHODS) ) 
        )
    def has_object_permission(self, request, view, obj):
        user =request.user 
        method = request.method
        return(
            user.is_authenticated and
            user.role == "customer" and
            method == "DELETE"  and
            obj.user==request.user and
            obj.status == "p" 
        )

class OrderAdSePermission(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        method = request.method
        return (
            user.is_authenticated and user.role in  ("admin","seller") and method in SAFE_METHODS
        )
    def has_object_permission(self, request, view, obj):
        user = request.user
        method = request.method
        return (
            user.is_authenticated and user.role in ("admin","seller") and method in ("PATCH","DELETE")
        )