from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib.auth import login

def register(request):

    if request.method == "POST":

        first = request.POST["first"]

        last = request.POST["last"]

        username = request.POST["username"]

        email = request.POST["email"]

        password = request.POST["password"]

        confirm = request.POST["confirm"]

        if password != confirm:

            messages.error(request, "Passwords do not match.")

            return redirect("register")

        if User.objects.filter(username=username).exists():

            messages.error(request, "Username already exists.")

            return redirect("register")

        User.objects.create_user(

            username=username,

            first_name=first,

            last_name=last,

            email=email,

            password=password

        )

        messages.success(request, "Account created successfully.")

        return redirect("login")

    return render(request, "register.html")


    def login_view(request):

    if request.method == "POST":

        username = request.POST["username"]

        password = request.POST["password"]

        user = authenticate(

            request,

            username=username,

            password=password

        )

        if user:

            login(request, user)

            return redirect("dashboard")

        else:

            messages.error(request, "Invalid credentials.")

    return render(request, "login.html")