from django.shortcuts import render, redirect
from django.urls import reverse
from django.http import HttpRequest, HttpResponse
from utils.validators import email_validator, name_validator, password_validator
from .models import User, Role
from django.contrib.auth.hashers import make_password, check_password

def login_page(request: HttpRequest):
    if request.method == "GET":
        if request.COOKIES.get('email') is not None:
            return redirect('/users/home/')
        return render(request, 'login.html')
    return login_validation(request)

def login_validation(request: HttpRequest):
    email = request.POST.get('email')
    password = request.POST.get('password')

    if email == '' or password == '':
        return render(request, 'login.html', {
            'error': 'Please enter email and password'
        })
    
    user = User.objects.filter(email=email).first()
    if user is None:
        return render(request, 'login.html', {
            'error': "Invalid Email or Password"
        })
    
    is_password_valid = check_password(password, user.password)
    if not is_password_valid:
        return render(request, 'login.html', {
            'error': "Invalid Email or Password"
        })
    response = redirect('/users/home')
    response.set_cookie(key='email', value=email)
    return response

def signup_page(request: HttpRequest):
    if request.method == "GET":
        return render(request, 'signup.html')
    return signup_validation(request)

def signup_validation(request: HttpRequest):
    name = request.POST.get('name')
    email = request.POST.get('email')
    password = request.POST.get('password')
    cpassword = request.POST.get('cpassword')

    if name == '' or password == '' or email == '' or cpassword == '':
        return render(request, 'signup.html', {
            'error': "Please Enter all the fields"
        })
    
    if not name_validator.validate(name):
        return render(request, 'signup.html', {'error': 'the name must not contain any number'})
    if not email_validator.validate(email):
        return render(request, 'signup.html', {'error': 'Please enter a valid email'})
    if not password_validator.validate(password):
        return render(request, 'signup.html', {'error': 'the password must contain length > 8, 1 small, 1 capital, 1 number, 1 special character'})

    if not password == cpassword:
        return render(request, 'signup.html', {'error': 'both the passwords should match'})
    
    existing_user = User.objects.filter(email=email)
    if existing_user.count() > 0:
        return render(request, 'signup.html', {
            "error": "Sorry, this email is not available"
        })

    customer_role = Role.objects.get(name="customer")
    
    user = User()
    user.name = name
    user.email = email
    user.password = make_password(password)
    user.role = customer_role
    user.save()

    return render(request, 'signup.html', {
        "success": "Signed up successfully"
    })
    
def home_page(request: HttpRequest):
    if request.COOKIES.get('email') is None:
        return redirect('/users/login')
    return render(request, 'home.html')

def logout(request:HttpRequest):
    response = redirect('/users/login')
    response.delete_cookie('email')
    return response