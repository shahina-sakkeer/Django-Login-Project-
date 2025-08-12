from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import cache_control
from django.core.cache import cache

# Create your views here.

@login_required(login_url='signin')
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def index(request):
    if not request.user.is_authenticated:
        return redirect('signin')
    
    if request.method == "POST":
        cache.clear()  # Clear the cache
        return redirect('signin')
    
    return render(request,"index.html")

@login_required(login_url='signin')
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def contact(request):
    return render(request,"contact.html")

    