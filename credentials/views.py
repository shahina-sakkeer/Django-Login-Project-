from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages,auth
from django.views.decorators.cache import cache_control
from django.core.cache import cache

# Create your views here.

# clear all cache
def clear_cache():
    cache.clear()

# Registrartion

def register(request):
    if request.method == "POST":
        username=request.POST["username"]
        email=request.POST["email"]
        password=request.POST["password1"]
        cpassword=request.POST["password2"]

        if password==cpassword:
            if User.objects.filter(username=username).exists():
                messages.info(request,"Username already taken")
                return redirect("signup")
            
            if User.objects.filter(email=email).exists():
                messages.info(request,"This email already exists")
                return redirect("signup")
            
            else:
                user=User.objects.create_user(username=username,email=email,password=password)
                user.save()
                print("user created")

        else:
            messages.info(request,"Password incorrect")
            return redirect("signup")

        return redirect("signin")
    return render(request,"register.html")

# Login

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def login(request):
   
    if request.method=="POST":
        username=request.POST["username"]
        password=request.POST["password"]

        user=auth.authenticate(username=username,password=password)
        if user is not None:
            auth.login(request,user)
            return redirect("home")
        
        else:
            messages.info(request,"Invalid username")
            return redirect("signin")
        
    if request.method == "GET":
        if request.user.is_authenticated:
            return redirect("home")
    clear_cache()

    return render(request,"login.html")

def logout(request):
    auth.logout(request)
    cache.clear()  # Clear the cache
    return redirect("signin")




