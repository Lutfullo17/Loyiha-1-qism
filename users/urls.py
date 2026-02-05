from django.urls import path

from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.logout1, name='logout'),
    path('verify_email/', views.Verify_EmailView.as_view(), name='verify_email'),
    # path('resend_code/', views.ResendCodeView.as_view(), name='resend_code'),
#
]