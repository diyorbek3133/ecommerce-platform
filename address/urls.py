from django.urls import path
from . import views
urlpatterns = [
    path("city/", views.city),
    path("city/<int:pk>/", views.city),
    path("pickupoint/",views.pickup_point),
    path("pickupoint/<int:pk>/",views.pickup_point)


]