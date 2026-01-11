from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("home/", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("login/", views.login, name="login"),
    path("signup/", views.signup, name="signup"),
    path("contact/", views.contact, name="contact"),
    path("contactus/", views.contact, name="contactus"),
    path("aboutus/", views.about, name="aboutus"),
    path("<path:pagename>/", views.pagenotfound, name="pagenotfound"),
]