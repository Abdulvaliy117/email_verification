from django.urls import path
from .views import home_view,register_view,email_sent_view,verify_email_view

urlpatterns = [
    path('', home_view, name='home'),
    path('register/', register_view, name='register'),
    path('email-sent/', email_sent_view, name='email_sent'),
    path('verify/<str:token>/', verify_email_view, name='verify_email'),
]
