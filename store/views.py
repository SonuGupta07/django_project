from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Product

def register_view(request):

    if request.method == "POST":

        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect("login")

    return render(request, "register.html")


def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request,user)
            return redirect('products')

    return render(request,'login.html')


def product_view(request):

    if not request.user.is_authenticated:
        return redirect('login')

    products = Product.objects.all()

    return render(
        request,
        'products.html',
        {'products':products}
    )


def logout_view(request):

    logout(request)

    return redirect('login')