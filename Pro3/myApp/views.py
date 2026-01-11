from django.shortcuts import render, HttpResponse

# Create your views here.

def home(request):
    return render(request, 'home.html')
    # return HttpResponse("Welcome to Home Page")

def about(request):
    return render(request, 'about.html')
    # return HttpResponse("Welcome to About Page")

def login(request):
    return render(request, 'login.html')
    # return HttpResponse("Welcome to Login Page")

def signup(request):
    return render(request, 'signup.html')
    # return HttpResponse("Welcome to Signup Page")

def contact(request):
    return render(request, 'contact.html')
    # return HttpResponse("Welcome to Contact Page")

def about(request):
    return render(request, 'about.html')
    # return HttpResponse("Welcome to About Us Page")

def pagenotfound(request, pagename):
    return HttpResponse("The '" + pagename + "' page was not found", status = 404)

