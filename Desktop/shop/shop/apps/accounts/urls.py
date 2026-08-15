from django.urls import path
from . import views, cb_views




urlpatterns = [
    path("login/", views.custom_login),
    path("register/", views.custom_register),
    path('profile/', views.profile),
    path('change-password/', views.change_password),
    path('logout/', views.logout),
    path('deactivate/', views.deactivate),
    path('otp-send/', cb_views.SendOTPCodeView.as_view()),
    path('otp-verify/', cb_views.VeryOTPView.as_view()),
    path('reset-password/', cb_views.ResetPasswordView.as_view()),
    path('otp-send-register/', cb_views.SendOTPCodeView.as_view()),
    path('otp-verify-register/', cb_views.VeryOTPView.as_view()),
    path('register/', cb_views.RegisterView.as_view()),
] 