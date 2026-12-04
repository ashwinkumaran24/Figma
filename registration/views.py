from django.shortcuts import redirect, render
from .models import EventRegistration

def register(request):
    if request.method == "POST":
        EventRegistration.objects.create(
            name=request.POST.get("name", "").strip(),
            email=request.POST.get("email", "").strip(),
            phone=request.POST.get("phone", "").strip(),
            event=request.POST.get("event", ""),
        )
        return redirect("success")

    return render(request, "registration/register.html")


def success(request):
    return render(request, "registration/success.html")
