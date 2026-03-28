from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.http import HttpRequest
from django.shortcuts import redirect, render


def login_author(request: HttpRequest):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("index")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect("index")
        else:
            messages.error(request, "Неверный логин или пароль")

    return render(request, "auth/login.html")

def logout_author(request: HttpRequest):
    logout(request)
    return redirect("login_author")
