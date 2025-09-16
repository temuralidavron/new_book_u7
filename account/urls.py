from django.urls import path

from .views import register_view, login_view, logout_view, forget_password_view, info_send_email, done_password_view, \
    google_login, google_callback, profile_view, edit_profile

app_name = "account"
urlpatterns = [
    path("register/", register_view, name="register"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("forget/", forget_password_view, name="forget_password"),
    path("info/", info_send_email, name="info_send_email"),
    path("done/", done_password_view, name="done"),
    path("google/", google_login, name="google_login"),
    path("callback/", google_callback, name="google_callback"),

    #profile
    path('profile/',profile_view,name='profile'),
    path('profile/edit/',edit_profile,name='profile-edit'),

]