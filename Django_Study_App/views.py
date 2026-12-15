from django.shortcuts import redirect, render
from django.http import HttpResponse
from .models import User

# Create your views here.

def login_page(request):
    return render(request, 'login.html')

def signup_page(request):
    return render(request, 'signup.html')

def signup_user(request):
    return render(request, 'signup.html')

def login_user(request):
    return render(request, 'login.html')

def home_page(request):
    return render(request, 'Index.html')

def django_setup_page(request):
    return render(request, '01 Django Setup.html')

def mvt_pattern_page(request):
    return render(request, '02 Django MVT Pattern.html')

def django_models_page(request):
    return render(request, '03 Django Models Fields.html')

def django_orm_methods_page(request):
    return render(request, '04 Django ORM Methods.html')

def django_rest_framework_page(request):
    return render(request, '05 Django Rest Framework.html')

def django_token_authentication_page(request):
    return render(request, '06 Django Token Authentication.html')

def signup_verification(request):
    if request.method == 'POST':
        # Get the form data from the request
        username = request.POST.get('User_Name')
        Phone_Number = request.POST.get('Mobile_Number')
        email = request.POST.get('Email_Address')
        password = request.POST.get('Password')
        Confirm_Password = request.POST.get('Confirm_Password')
        print(username, Phone_Number, email, password, Confirm_Password,"<--------------- Signup Verification")

        User.objects.create(
            name=username, 
            mobile_number=Phone_Number, 
            email=email, 
            password=password)

        return redirect('login_page')


def login_verification(request):
    if request.method == 'POST':
        email = request.POST.get('Email_ID')
        password = request.POST.get('Pass_Word')
        print(email, password, "<--------------- Login_Verification")
        user_exists = User.objects.filter(email=email, password=password).exists()

        if user_exists:
            return redirect('home_page')
        else:
            return redirect('signup_page')

