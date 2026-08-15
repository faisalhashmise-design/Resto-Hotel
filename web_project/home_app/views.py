
from django.shortcuts import render, redirect
from home_app.models import BookTable, ItemsList, Feedback, AboutUs
from django.contrib.auth import authenticate, login as auth_login, logout

from django.contrib.auth.models import User
#from django.contrib.auth import authenticate, login as auth_login
from django.contrib import messages


def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if username and email and password1 and password2:
            if password1 != password2:
                messages.error(request, "Passwords do not match.")
            elif User.objects.filter(username=username).exists():
                messages.error(request, "Username already taken.")
            else:
                User.objects.create_user(username=username, email=email, password=password1)
                messages.success(request, "Signup successful! Please log in.")
                return redirect('login')
        else:
            messages.error(request, "Please fill all fields.")

    return render(request, 'login.html')


def home(request):
    Items = BookTable.objects.all()
    list = ItemsList.objects.all()
    review = Feedback.objects.all()   
    return render(request, 'home.html', {"Items": Items, "list": list, "review": review })


def about(request):
    data = AboutUs.objects.all()
    return render(request, 'about.html', {"data": data })

def menu(request):
    Items = BookTable.objects.all()
    list = ItemsList.objects.all()
    return render(request, 'menu.html' , {"Items": Items, "list": list })

def order(request):
    return render(request, 'order.html')

def contact(request):
    return render(request, 'contact.html')

def feedback(request):
    return render(request, 'feedback.html')


def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html')


def book_table(request):
    message = ""
    if request.method == 'POST':
        name = request.POST.get('user_name')
        email = request.POST.get('user_email')
        phone = request.POST.get('phone_number')
        date = request.POST.get('booking_data')
        number_of_people = request.POST.get('total_person')

        if name and email and phone and date and number_of_people:
            data = BookTable(
                name=name, 
                email=email, 
                phone=phone, 
                date=date, 
                number_of_people=int(number_of_people)
            )
            data.save()
            message = "Booking Successful!"
        else:
            message = "Please fill all fields!"
            
    return render(request, 'book_table.html', {"message": message})

from django.contrib.auth import logout

def logout_view(request):
    logout(request)
    return redirect('login')