from django.urls import path
from . import views

urlpatterns = [
    path("login.html", views.login),
    path("register.html/",views.register),
    path("admin.html",views.admin),
    path("seller.html",views.seller),
    path("customer.html",views.customer)
]