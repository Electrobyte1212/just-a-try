from django.shortcuts import render,redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from .models import reservation,Product,cart_items
# Create your views here.


def userlogin(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('/home')
        else:
            messages.error(request,"Username or password donot match")
    return render(request,'login.html')

def usersignup(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        conf_pass=request.POST.get('conf_pass')

        if password!=conf_pass:
            messages.error(request,"The passwords donot match")
        
        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already exits")

        user = User.objects.create_user(username=username,password=password)
        user.save()
        
        return redirect('home')
    return render(request,'signup.html')

def userlogout(request):
    logout(request,User)
    return redirect('userlogin')

def order(request):
    products=Product.objects.all()
    return render(request,"order.html",{"products":products})


def reservation_view(request):
    if request.method=='POST':
        fullname=request.POST.get('fullname')
        email=request.POST.get('email')
        date=request.POST.get('date')
        time=request.POST.get('time')
        guests=request.POST.get('guests')
        
        special_request=request.POST.get('special_request')

        reservation.objects.create(
            fullname=fullname,
            email=email,
            date=date,
            time=time,
            guests=guests,
            
            special_request=special_request
        )
       
        messages.success(request,"Reservation done Successfully")
        return redirect('home')
    return render(request,"reservation.html")


def home(request):
    return render(request,"homepage.html")
    
def add_products(request):
    if request.method == 'POST':
        name=request.POST.get('name')
        price=request.POST.get('price')
        image=request.FILES.get('image')
        description=request.POST.get('description')

        Product.objects.create(
            name=name,
            price=price,
            image=image,
            description=description
        )
        messages.success(request,"Product created successfully")
        return redirect('home')
    return render(request,"add_product.html")


def add_to_cart(request):
    if request.method == 'POST':
        product_id=request.POST.get('product_id')
        product=Product.objects.get(id=product_id)
        cart_items.objects.create(
            name=product.name,
            price=product.price,
            image=product.image
        )
        messages.success(request,"Successfully added to cart")
        return redirect('home')
    return render(request,"cart.html")

def cart(request):
    items=cart_items.objects.all()
    return render(request,"cart.html",{"cart":items})

