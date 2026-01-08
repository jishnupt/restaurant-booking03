from django.shortcuts import render,redirect
from .forms import RegForm,RestauForm,Menu_add_Form,BookingForm
from django.contrib.auth import authenticate,login,logout
from .models import Restaurants,Menu,Booking
from datetime import date

# Create your views here.

def homepage(request):
    rest = Restaurants.objects.all()
    return render(request,'home.html',{'rest':rest})

def customer_register(request):
    if request.method == 'POST':
        form = RegForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(login_page)
    else:
        form = RegForm()
    return render(request,'customer_reg.html',{'form':form})

def admin_register(request):
    if request.method == 'POST':
        form = RegForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.role = 'admin'
            data.save()
            return redirect(login_page)
    else:
        form = RegForm()
    return render(request,'admin_reg.html',{'form':form})

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get('user')
        password = request.POST.get('pass')
        user = authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            if user.role == 'admin':
                return redirect(admin_dashbord)
            if user.role == 'buyer':
                return redirect(homepage)
    return render(request,'login.html')

def error(request):
    return render(request,'error.html')

def customer_dashbord(request):
    if request.user.role != 'buyer':
        return redirect(error)
    else:
        return render(request,'customer_page.html')

def admin_dashbord(request):
    if request.user.role != 'admin':
        return redirect(error)
    else:
        rest = Restaurants.objects.all()
        return render(request,'admin_page.html',{'rest':rest})
    
def AddRestau(request):
    if request.method == 'POST':
        form = RestauForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect(admin_dashbord)
    else:
        form = RestauForm()
    return render(request,'addrestau.html',{'form':form})

def logoutpage(request):
    if request.method == 'POST':
        logout(request)
        return redirect(homepage)
    else:
        return render(request,'logout.html')
    
def view_restau(request,rid):
    menu = Menu.objects.filter(restau = rid)
    rest = Restaurants.objects.get(id = rid)
    return render(request,'view_restau.html',{'rest':rest,'menu':menu})

def Add_menu(request):
    if request.method == 'POST':
        form = Menu_add_Form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect(admin_dashbord)
    else:
        form = Menu_add_Form()
    return render(request,'addmenu.html',{'form':form})

def Booking_now(request,pid):
    today = date.today()
    restau = Restaurants.objects.get(id = pid)
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.customer = request.user
            data.restaurant = restau
            data.save()   
            return redirect(homepage)
    else:
        form = BookingForm()
    return render(request,'booking_page.html',{'form':form,'today':today})

def all_bookings(request,cid):
    bookins = Booking.objects.filter(restaurant = cid)
    rest = Restaurants.objects.get(id = cid)
    return render(request,'bookings.html',{'rest':rest,'bookins':bookins})


def acceptbooking(request,bid):
    boo = Booking.objects.get(id=bid)
    boo.status = 'approved'
    boo.save()
    return redirect(admin_dashbord)

def rejectbooking(request,bid):
    boo = Booking.objects.get(id = bid)
    boo.status = 'rejected'
    boo.save()
    return redirect(admin_dashbord)

def edit_restau(request,rid):
    rest = Restaurants.objects.get(id = rid)
    if request.method == 'POST':
        form = RestauForm(request.POST,request.FILES,instance=rest)
        if form.is_valid():
            form.save()
            return redirect(admin_dashbord)
    else:
        form = RestauForm(instance=rest)
    return render(request,'edit_restau.html',{'form':form})

def my_bookings(request):
    bookin = Booking.objects.filter(customer = request.user)
    if request.user.role != 'buyer':
        return redirect(error)
    else:
        return render(request,'mybooking.html',{'bookin':bookin})


    
