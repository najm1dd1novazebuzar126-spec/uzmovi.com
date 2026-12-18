from django.http import request
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout,  get_user_model
from django.contrib import messages
import logging
from django.contrib.auth.decorators import login_required
logger = logging.getLogger(__name__)
# Create your views here.
def register(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirum_password = request.POST.get("confirm_password")
        
        if password != confirum_password:
            messages.error(request, "Parollar bir xil emas")
            return redirect("register")
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email allaqachon mavjud")
            return redirect("register")
        
        user = User.objects.create_user(email=email, username=username, password=password)
        user.save()
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            messages.success(request, "Ro'yxatdan muvaffaqiyatli o'tdingiz")
            return redirect("home")
        
        messages.error(request, "Ro'yxatdan o'tishda xatolik")
        return redirect("register")
    return render(request, "register.html")



def login(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not username:
            logger.error("Username bosh qaytadan kiritilishi kerak")
            messages.error(request, "Username bosh qaytadan kiritilishi kerak")
            return redirect("login")
        
        try:
            user =User.objects.get(username=username)
            if not password:
                logger.error("Parol bosh qaytadan kiritilishi kerak")
                messages.error(request, "Parol bosh qaytadan kiritilishi kerak")
                return redirect("login")
            
            user = authenticate(request, username=username, password=password)
            if user:
                auth_login(request, user)
            
                return redirect("home")
            else:
                logger.error(f"Foydalanuvchi {username} tizimga kirmadi, noto'g'ri parol")
                messages.error(request, "Noto'g'ri username yoki parol")
                return redirect("login")
        except User.DoesNotExist:
            logger.error(f"Foydalanuvchi {username} tizimga kirmadi, foydalanuvchi mavjud emas")
            messages.error(request, "Foydalanuvchi mavjud emas")
            return redirect("login")
    return render(request, "login.html")





def logout_view(request):
    
    logout(request)
    messages.success(request, "Siz tizimdan chiqdingiz")
    return render(request, "logout.html", )


def delete_account(request):
    if request.method == "POST":
        user = request.user
        user.delete()
        messages.success(request, "Hisobingiz muvaffaqiyatli o'chirildi.")
        return redirect("register")
    
    return redirect("profile")