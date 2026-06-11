from django.urls import path
from django.contrib.auth import views as auth_views

from .views import *


urlpatterns = [
    path("" ,index ,name="index"),
    path("about/" ,about ,name="about"),
    path("contact/" ,contact ,name="contact"),
    path("menu/" ,menu ,name="menu"),
    path("services/" ,services ,name="services"),
    path("testemonial/" ,testemonial ,name="testemonial"),
    # =========================================================
    #          Auth Part
    # ===========================================================

path("register/" ,register ,name="register"),
path("login/" ,log_in ,name="login"),
path("logout/" ,log_out ,name="logout"),
path("password_change/" ,password_change ,name="password_change"),
path('password_reset/', auth_views.PasswordResetView.as_view(template_name="accounts/password_reset.html"), name='password_reset'),
path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name="accounts/password_reset_done.html"), name='password_reset_done'),
path('password_reset_confirm/<uidb64>/<token>/',auth_views.PasswordResetConfirmView.as_view(template_name="accounts/password_reset_confirm.html"), name='password_reset_confirm'),
path('password_reset_complete/', auth_views.PasswordResetCompleteView.as_view(template_name="accounts/password_reset_complete.html"), name='password_reset_complete')

]