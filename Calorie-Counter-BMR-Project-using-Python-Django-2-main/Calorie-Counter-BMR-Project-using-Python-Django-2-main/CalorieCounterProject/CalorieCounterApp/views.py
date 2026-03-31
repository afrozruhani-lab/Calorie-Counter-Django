from django.shortcuts import render, redirect
from .models import *
from .forms import *

from django.contrib import messages

from django.contrib.auth import login, logout, authenticate

from django.contrib.auth.decorators import login_required

from datetime import date

from django.db.models import Sum

# Create your views here.


def register_page(req):

    if req.method == "POST":
        Username=req.POST.get("Username")
        Email=req.POST.get("Email")
        Password=req.POST.get("Password")
        confirm_password=req.POST.get("confirm_password")

        exist_user=User.objects.filter(username=Username).exists()
        if exist_user:
            messages.warning(req, "User Already Exist")
            return redirect("register")
        
        if Password == confirm_password:
            user= User.objects.create_user(
                username=Username,
                email=Email,
                password=Password
            )
            if user:
                UserProfileModel.objects.create(
                    users=user
                )

            messages.success(req, "Account Create Success")
            return redirect("dashboard")


    return render(req, "register.html")


def login_page(req):

    if req.method == "POST":
        Username=req.POST.get("Username")
        Password=req.POST.get("Password")

        User=authenticate(req, username=Username, password=Password)

        if User:
            login(req, User)
            messages.success(req, "Login Success")
            return redirect("dashboard")
        else:
            messages.warning(req, "Credential not Match")
            return redirect("login")


    return render(req, "login.html")

def logout_page(req):

    logout(req)
    messages.success(req, "Logout Sucsess")

    return redirect("login")



from django.db.models import Sum

@login_required
def dashboard(req):
    current_user = req.user
    today = date.today()

    # ✅ Only current user's data
    daily_consumed_calori = DailyConsumedCalorieModel.objects.filter(users=current_user, date=today)

    total_consumed_calori = TotalConsumedModel.objects.filter(users=current_user)

    # ✅ SAFE: no crash if empty
    today_total = TotalConsumedModel.objects.filter(
        users=current_user,
        date=today
    ).aggregate(total=Sum('total_calories'))

    today_consumed_calorie = today_total['total'] or 0

    # user profile
    profile = current_user.profile_user
    gender = profile.Gender
    weight = profile.Weight
    height = profile.Height
    age = profile.Age

# ✅ Check missing data
    if not all([gender, weight, height, age]):
        messages.warning(req, "Please complete your profile first")
        return redirect("profile_update")

    # BMR calculation
    if gender == "Male":
        BMR = 66.47 + (13.75 * weight) + (5.003 * height) - (6.755 * age)
    else:
        BMR = 655.1 + (9.563 * weight) + (1.850 * height) - (4.676 * age)

    remaining = BMR - today_consumed_calorie

    context = {
        'daily_consumed_calori': daily_consumed_calori,
        'total_consumed_calori': total_consumed_calori,
        'BMR': round(BMR, 2),
        'today_consumed_calorie': today_consumed_calorie,
        'remaining': round(remaining, 2)
    }

    return render(req, "dashboard.html", context)


def profile_view(req):


    return render(req, "profile.html")

@login_required
def profile_update(req):
    current_user=req.user
    user_data=UserProfileModel.objects.get(users=current_user)

    if req.method == "POST":
        profile_form=UserProfileForm(req.POST, instance=user_data)
        if profile_form.is_valid():
            profile_form.save()
            return redirect("profile_view")

    profile_form=UserProfileForm(instance=user_data)

    context={
        'profile_form':profile_form
    }


    return render(req, "profile_update.html", context)



@login_required
def add_calorie(req):

    if req.method == "POST":
        daily_calori_form = DailyConsumedCalorieForm(req.POST)

        if daily_calori_form.is_valid():
            calori_form = daily_calori_form.save(commit=False)
            calori_form.users = req.user
            calori_form.save()

            selected_date = calori_form.date   # ✅ FIX

            calori_data = TotalConsumedModel.objects.filter(
                users=req.user,
                date=selected_date
            ).first()

            if calori_data:
                calori_data.total_calories += calori_form.Calorie_consumed
                calori_data.save()
            else:
                TotalConsumedModel.objects.create(
                    users=req.user,
                    total_calories=calori_form.Calorie_consumed,
                    date=selected_date
                )

            return redirect("dashboard")

    daily_calori_form = DailyConsumedCalorieForm()

    return render(req, 'add_calorie.html', {
        'daily_calori_form': daily_calori_form
    })