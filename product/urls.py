from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views
urlpatterns =[
    path("customer/",views.product_customer),
    path("customer/<int:pk>/",views.product_customer),
    path("category/",views.category),
    path("category/<int:pk>/",views.category),




]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)