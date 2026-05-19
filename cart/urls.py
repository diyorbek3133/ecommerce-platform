from django.urls import path
from . import views
urlpatterns = [
    path("productc/",views.product_customer),
    path("product/category/",views.product_category),
    path("items/",views.cart_items),
    path("items/<int:pk>/",views.cart_items),
    path("item/detail/",views.cart_s)

]

