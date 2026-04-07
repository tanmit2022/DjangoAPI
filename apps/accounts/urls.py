from django.urls import path
from .views import SignupView,ChangePasswordView, LoginView,UserProfileView,logout,forgot_password,reset_password,resend_otp



urlpatterns = [
    # path('signup/', signup),
    #path('login/', login),
    path('logout/', logout),
    # path('change-password/', change_password),
    path('forgot-password/', forgot_password),
    path('reset-password/', reset_password),
    path('resend-otp/', resend_otp),
    path('signup/', SignupView.as_view(), name='signup'),
    path('login/', LoginView.as_view(), name='login'),
    path('change-password/', ChangePasswordView.as_view()),
    path('user-profile/', UserProfileView.as_view()),
    ]
