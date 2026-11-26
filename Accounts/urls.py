
from django.contrib import admin
from django.urls import include, path

from Accounts.views import LoginUser, LogoutUser, RegisterUser, TestView

urlpatterns = [
    path('logout', LogoutUser.as_view(), name='logout'),
    path('register', RegisterUser.as_view(), name='register'),
    path('login', LoginUser.as_view(), name='login'),
    path('test', TestView.as_view(), name='test'),   
]

