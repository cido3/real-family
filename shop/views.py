import email
from email import message
from itertools import product
from multiprocessing import context
from os import curdir
import datetime
from re import template
from sqlite3 import complete_statement
from unicodedata import name
from django import forms
from django.core import paginator
from django.conf import settings
from django.dispatch import receiver
from django.shortcuts import get_object_or_404, redirect, render
from requests import request
from .models import *
from django.core.paginator import Paginator
from .forms import CreateUserForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import authenticate,logout
from django.contrib.auth import login as login_auth
from django.contrib.auth.decorators import login_required
from django.template.loader import render_to_string
from django.core import mail
from django.core.mail import send_mail
from django.core.mail.message import EmailMessage
from django.http import JsonResponse
import json
from .utils import *
import datetime
from .cart import Cart




# Create your views here.
def index(request):
    data = cartData(request)
    cartItems = data['cartItems']
    product_objects = Products.objects.order_by('-id')[:6]
    slides = Slides.objects.all()

#search code
    item_name = request.GET.get('item_name')
    if item_name != '' and item_name is not None:
        product_objects = product_objects.filter(title__icontains=item_name)
    else:
        product_objects = Products.objects.order_by('-id')[:6]

#paginator code
    paginator = Paginator(product_objects, 8)
    page = request.GET.get('page')
    product_objects = paginator.get_page(page)
    nums = "a" * product_objects.paginator.num_pages

    return render(request, 'shop/index.html',{
        'product_objects': product_objects, "cartItems": cartItems,'nums':nums, 'slides':slides
    })
 
def detail(request, id):
    product_object = Products.objects.get(id=id)
    return render(request, 'shop/detail.html', {"product_object": product_object,})

#@login_required(login_url="login")
def checkout(request):
    data = cartData(request)
    cartItems = data['cartItems']
    order = data['order']
    items = data['items']

    context = {'items':items, 'order':order, 'cartItems':cartItems}
    #if request.user.customer == '':
       # messages.info(request, 'Not logged in') 
    return render(request, 'shop/checkout.html', context)
    
    ''' if request.method == "POST":
        items = request.POST.get('items',"")
        name = request.POST.get('name',"")
        email = request.POST.get('email',"")
        address = request.POST.get('address',"")
        city = request.POST.get('city',"")
        state = request.POST.get('state',"")
        zipcode = request.POST.get('zipcode',"")
        total = request.POST.get('total',"")

        order = Order(items=items,name=name,email=email,address=address,city=city,state=state,zipcode=zipcode,total=total) 
        order.save() '''
'''def cart(request):
	data = cartData(request)

	cartItems = data['cartItems']
	order = data['order']
	items = data['items']

	context = {'items':items, 'order':order, 'cartItems':cartItems}
	return render(request, 'shop/cart.html', context)'''
def cart(request):
    data = Cart(request)
    context = { 'cart': data}
    return render(request, 'shop/cart.html',context)
    
'''
def signup(request):
    if request.user.is_authenticated:
        return redirect('index')
    else:
        form = CreateUserForm()
        if request.method == 'POST':
            form = CreateUserForm(request.POST)
            if form.is_valid():
                usern = form.save()
                user = form.cleaned_data.get('username')
                femail = form.cleaned_data.get('email')
                messages.success(request, 'Account has been created for ' + user)
                Customer.objects.create(
                    user=usern,
                    name=user,
                    email=femail,
                )'''
                #THE EMAIL
'''from_email = settings.EMAIL_HOST_USER
                connection = mail.get_connection()
                connection.open()


                email_message = mail.EmailMessage(f'Email from Cedstore', f'Dear, {user} thanks for creating an account with us \nVisit us and begin your journey of good deals \nFor more email us ',
                from_email,
                [femail],
                connection=connection)

                connection.send_messages([email_message])
                connection.close()'''
                #messages.info(request, "an email has been sent")

           #     return redirect('login')
        #context = {'form':form}
        #return render(request, 'shop/signup.html', context) 
'''
def login(request):
    if request.user.is_authenticated:
        return redirect('index')
    else:
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')

            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login_auth(request, user)
                return redirect('index')
            else:
                request.user = "not logged in"
                messages.info(request, 'Username Or Password is incorect')    

        context = {}
        return render(request, 'shop/login.html', context)

def logoutuser(request):
    logout(request)
    return redirect('login')
'''
def updateItem(request):
    data = json.loads(request.body)
    productId = data['productId']
    action = data['action']
    print('Action:', action)
    print('ProductId:', productId)

    #customer = request.user.customer
    product = Products.objects.get(id=productId)
    #order,  created = Order.objects.create(customer=customer, complete=False)
    orderItem, created = OrderItem.objects.get_or_create( product=product) #order=order,

    if action == 'add':
        orderItem.quantity = (int(orderItem.quantity) + 1)
    elif action == 'remove':
        orderItem.quantity = (int(orderItem.quantity) - 1)

    orderItem.save()

    if orderItem.quantity <= 0:
        orderItem.delete()

    #customer, created = Customer.objects.get_or_create(user=request.user)

    return JsonResponse('item was added', safe=False)

def processOrder(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        dd = json.loads(request.POST.get('dd'))
        response =  JsonResponse({'cart':dd})
        return response

@login_required(login_url="login")
def user_Orders(request):
    user = request.user.customer
    orders = Order.objects.filter(customer=user).filter(complete=True)
    return render(request, 'shop/orders.html', {'orders':orders, "user":user}) 

def cart_item(request):
    cart = Cart(request)
    if request.POST.get('action') == 'post':
        product_id = int(request.POST.get('productid'))
        product_qty = int(request.POST.get('productqty'))
        prod = get_object_or_404(Products, id=product_id)
        cart.add(product=prod, qty = product_qty)
        cartqty = cart.__len__()
        response =  JsonResponse({'cart':cartqty})
        return response
    
def update_cart(request):
    cart = Cart(request)
    if request.POST.get('action') == 'add':
        product_id = int(request.POST.get('productid'))
        #product_qty = int(request.POST.get('productqty'))
        prod = get_object_or_404(Products, id=product_id)
        cart.add_cart(product=prod)
        i = cart.get_total_price()
        cartqty = cart.__len__()
        response =  JsonResponse({'price':str(i), 'items': str(cartqty)})
       
    elif request.POST.get('action') == 'remove':
        product_id = int(request.POST.get('productid'))
        prod = get_object_or_404(Products, id=product_id)
        cart.delete_cart(product=prod)
        qt = cart.get_qty(product=prod)
        cartqty = cart.__len__()
        i = cart.get_total_price()
        response =  JsonResponse({'price':str(i), 'items': str(cartqty), 'qty': qt})
    elif request.POST.get('action') == 'delete':
        product_id = int(request.POST.get('productid'))
        prod = get_object_or_404(Products, id=product_id)
        cart.delete_item(product=prod)
        cartqty = cart.__len__()
        i = cart.get_total_price()
        response =  JsonResponse({'price':str(i), 'items': str(cartqty)})
    return response

def blog(request):
    blogs = Blog.objects.all()
    return render(request, 'shop/blog.html', {'blogs':blogs})

def single_blog(request, id):
    blog = Blog.objects.get(id=id)
    return render(request, 'shop/single-blog.html', {'blog':blog})

def contacts(request):
    return render(request, 'shop/contacts.html')

def about(request):
    return render(request, 'shop/about.html')

def products(request):
    product_objects = Products.objects.order_by('-id')

    #search code
    item_name = request.GET.get('item_name')
    if item_name != '' and item_name is not None:
        product_objects = product_objects.filter(title__icontains=item_name)
    else:
        product_objects = Products.objects.order_by('-id')

    #paginator
    paginator = Paginator(product_objects, 8)
    page = request.GET.get('page')
    product_objects = paginator.get_page(page)
    nums = "a" * product_objects.paginator.num_pages
    return render(request, 'shop/products.html', {
        'product_objects': product_objects, 'nums':nums,
    })

def faq(request):
    return render(request, 'shop/faq.html')
   

def not_found(request, exception):
    return render(request, 'shop/404.html') 

def check(request):
    return render(request, 'shop/check.html')