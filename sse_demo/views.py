from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def sse_vanilla_view(request):
    return render(request, "sse_demo/vanilla.html")


@login_required
def sse_htmx_view(request):
    return render(request, "sse_demo/htmx.html")
