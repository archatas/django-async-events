from django.urls import path
from . import views

urlpatterns = [
    path("", views.websocket_vanilla_view, name="websocket_vanilla"),
    path("htmx/", views.websocket_htmx_view, name="websocket_htmx"),
]
