from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.sse_vanilla_view, name="sse_vanilla"),
    path("htmx/", views.sse_htmx_view, name="sse_htmx"),
    path(
        "events/", include("django_eventstream.urls"), {"channels": ["user-activity"]}
    ),
]
