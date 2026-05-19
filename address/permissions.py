from rest_framework.permissions import BasePermission,SAFE_METHODS



class CityPermission(BasePermission):
    def has_permission(self, request, view):
        method = request.method
        user =request.user

        return(
            (user.is_authenticated and method in SAFE_METHODS) or
            (user.is_authenticated and user.role == "admin")
        )
    def has_object_permission(self, request, view, obj):
        user =request.user
        return(
            (user.is_authenticated and user.role == "admin")
        )

class PickUpPointPermission(BasePermission):
    def has_permission(self, request, view):
        user =request.user
        method=request.method
        return(
            (user.is_authenticated and method in SAFE_METHODS) or
            (user.is_authenticated and user.role == "admin")
        )
    
