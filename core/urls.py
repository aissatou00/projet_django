from django.urls import path

from . import views

urlpatterns = [
    path("version", views.index, name="version"),
    path("ping", views.ping, name="ping"),
]
