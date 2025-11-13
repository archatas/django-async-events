from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def websocket_vanilla_view(request):
    return render(request, "websocket_demo/vanilla.html")


@login_required
def websocket_htmx_view(request):
    return render(request, "websocket_demo/htmx.html")
