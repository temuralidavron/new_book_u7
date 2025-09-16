import requests
from django import forms
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
# from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.utils.timezone import now

from account.forms import CustomUserForm, LoginForm, ForgetPasswordForm, DonePasswordForm, ProfileForm
from account.models import CustomUser, Code, Profile
from account.utils import send_html_email
from config import settings


# Create your views here.


def register_view(request):
    if request.method == "POST":
        form=CustomUserForm(request.POST)
        if form.is_valid():
            form.save()
            # send_mail(
            #     subject=f'{form.cleaned_data["username"]} Books saytimizga Xush kelibsiz',
            #     message="Endi ssaytimizda foydalanishingiz mumkin",
            #
            #     from_email="aliyer.temur95@gmail.com",
            #
            #     recipient_list=[form.cleaned_data['email']],
            #
            #     fail_silently=False,
            #
            # )
            return redirect("account:login")
    else:
        form=CustomUserForm()
    return render(request, "account/register.html", {"form":form})


def login_view(request):
    if request.method == "POST":
        form=LoginForm(request.POST)
        if form.is_valid():
            username=form.cleaned_data.get("username")
            password=form.cleaned_data.get("password")
            user=authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("book:list-book")

    else:
        form=LoginForm()
    return render(request, "account/login.html", {"form":form})


def logout_view(request):

    logout(request)
    return redirect("account:login")


def forget_password_view(request):
    if request.method == "POST":
        form=ForgetPasswordForm(request.POST)
        if form.is_valid():
            email=form.cleaned_data.get("email")
            user=CustomUser.objects.filter(email=email).first()
            # print(user.username)
            if user:
                code=Code.objects.create(user=user)
                print('yaralgan vaqti',code.verify_time)
                # print(user.username)

                send_html_email(
                    to_email=user.email,
                    code=code.code,
                    username=user.username,

                )
                return redirect('account:info_send_email')


    form=ForgetPasswordForm()
    return render(request, "account/forget_password.html", {"form":form})


def info_send_email(request):
    return render(request, "account/info.html")


def done_password_view(request):
    username=request.GET.get("name")
    if request.method == "POST":
        form=DonePasswordForm(request.POST)
        if form.is_valid():
            password=form.cleaned_data.get("password")
            re_password=form.cleaned_data.get("re_password")
            user=CustomUser.objects.filter(username=username).first()
            code=form.cleaned_data.get("code")
            if user is None:
                raise forms.ValidationError("Siz royxatdan otmagansiz")
            user_code=Code.objects.filter(code=code,user=user,verify_time__gt=now()).first()
            # print('tugash vaqti',user_code.verify_time)
            # print(now(),"hozirgi vaqt")
            print(user_code.code)
            print(form.cleaned_data.get('code'))
            if user_code is None:
                raise forms.ValidationError("Kodingiz eskirgan yoki xato")
            if password!=re_password:
                raise forms.ValidationError("Parollar mos emas")
            user.set_password(password)
            user.save()
            return redirect("account:login")

    form=DonePasswordForm()
    return render(request, "account/done_password.html", {"form":form})


# google login

def google_login(request):
    auth_url = (
        f"{settings.GOOGLE_AUTH_URL}"
        f"?client_id={settings.GOOGLE_CLIENT_ID}"
        f"&redirect_uri={settings.GOOGLE_REDIRECT_URI}"
        f"&response_type=code"
        f"&scope=openid email profile"
        f"&access_type=offline"
        f"&prompt=consent"
    )
    return redirect(auth_url)




def google_callback(request):
    code = request.GET.get('code')
    if not code:
        return HttpResponse("Kod yo‘q", status=400)

    token_data = {
        "code": code,
        "client_id": settings.GOOGLE_CLIENT_ID,
        "client_secret": settings.GOOGLE_CLIENT_SECRET,
        "redirect_uri": settings.GOOGLE_REDIRECT_URI,
        "grant_type": "authorization_code",
    }

    # Access token olish
    token_response = requests.post(settings.GOOGLE_TOKEN_URL, data=token_data)
    token_json = token_response.json()
    access_token = token_json.get("access_token")

    if not access_token:
        return HttpResponse("Access token olinmadi", status=400)

    # User ma’lumotlarini olish
    user_info_response = requests.get(
        settings.GOOGLE_USER_INFO_URL,
        headers={"Authorization": f"Bearer {access_token}"}
    )

    user_info = user_info_response.json()
    # print(user_info)
    username=user_info.get("given_name")
    email=user_info.get("email")
    user=CustomUser.objects.filter(username=username,email=email).first()
    if user:
        print('bor')
        login(request, user)
        return redirect("book:list-book")
    else:
        user=CustomUser.objects.create(
            username=user_info.get("given_name"),
            email=user_info.get("email"),
        )
        login(request, user)
        return redirect("book:list-book")





def profile_view(request):
    profile = Profile.objects.get(user=request.user)
    context = {
        "profile": profile,
    }
    return render(request, "account/profile.html",context)


def edit_profile(request):
    user = request.user
    profile = Profile.objects.get(user=user)
    if request.method == "POST":
        form=ProfileForm(request.POST, request.FILES,instance=profile)
        if form.is_valid():
            form.save()
            return redirect("account:profile")
    else:
        form=ProfileForm(instance=profile)

    return render(request, "account/edit_profile.html",{"form":form, 'profile':profile})