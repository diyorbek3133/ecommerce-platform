from django.urls import path
from . import views
urlpatterns = [
    path("register/",views.register_user),
    path("login/",views.login),
    path("manage/",views.manage_user),
    path("manage/<uuid:uuid>/",views.manage_user)

]