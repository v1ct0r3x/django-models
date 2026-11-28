from django.contrib import messages
from django.shortcuts import redirect, render

from .models import Contact, User


# Create your views here.
def index(requests):
    return render(requests, "index.html")


def contact(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # Save the contact form data to the databse
        contact = Contact(full_name=full_name, email=email, subject=subject, message=message)
        contact.save()

        messages.success(request, "Thank you for contacting us.")
        return redirect("contact")

    return render(request, "contact.html")


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("register")

        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("register")

        elif User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect("register")

        else:
            user = User(username=username, email=email, password=password)
            user.save()
            messages.success(request, "Account created successfully.")
            return redirect("register")

    return render(request, "register.html")
