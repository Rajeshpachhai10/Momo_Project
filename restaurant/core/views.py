from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from django.core.mail import send_mail
from django.template.loader import render_to_string
from datetime import datetime
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
import re 
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm

import logging 
logger=logging.getLogger("django")

# Create your views here.

def index(request):
    category=None
    momo=None
    try:
        if request.method=="POST":
            
            name=request.POST['name']
            number=request.POST['number']
            email=request.POST['email']
            message=request.POST['message']
            

            if len(name)<=3 or len(name)>100:
                messages.error(request ,"Please enter a valid name!!")
                return redirect('index')
            
            Details.objects.create(name=name ,number=number,email=email ,message=message)

            subject = "Thank You for the Review"
            message = render_to_string("core/email_msg.html" , {
                "name" : name ,
                "date":datetime.now()})
            from_email='pachhairajesh30@gmail.com'
            recipient_list=[email,'pachhairajesh30@gmail.com']
            

            send_mail(
                subject=subject ,
                message="" ,
                from_email=from_email ,
                recipient_list=recipient_list,
                html_message=message,   
                fail_silently=False
            )

            messages.success(request ,"Your message is submitted sucessfully!!")
            return redirect('index')
        
        category=Category.objects.all()

        category_id=request.GET.get('category')

        if category_id=="all":
            momo=Momo.objects.all()
            
        elif category_id:
            momo=Momo.objects.filter(category=category_id)

        else:
            momo=Momo.objects.all()

    except Exception as e:
         logger.error(e,exc_info=True)
        
     

    context={
        'category':category,
        'momo':momo
    }
    return render(request ,"core/index.html" ,context)

@login_required(login_url='login')
def about(request):
    return render(request ,"core/about.html")


def contact(request):
    return render(request ,"core/contact.html")


@login_required(login_url='login')
def menu(request):
        category=Category.objects.all()
        return render(request,"core/menu.html",{"category":category})

def services(request):
    return render(request ,"core/services.html")

def testemonial(request):
    return render(request ,"core/testemonial.html")

'''
=============================================================================================================
                                   Auth Part
=============================================================================================================

'''


def register(request):
    if request.method == 'POST':
        fname=request.POST['first_name']
        lname=request.POST['last_name']
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']  
        password1=request.POST['password1']  

        if password==password1:
                if User.objects.filter(username=username).exists():
                    messages.error(request,"Username is already exists")
                    return redirect('register')
                
                if User.objects.filter(email=email).exists():
                    messages.error(request,"Email is already exists")
                    return redirect('register')
                
                # if not re.search(r"[A-Z]",password):
                #      messages.error(request,"Your password must contain atleast one upper character")
                #      return redirect('register')
                # if not re.search(r"\d",password):
                #      messages.error(request,"Your password must contain atleast one  digit")
                #      return redirect('register')
                # if not re.search(r"\W",password):
                #      messages.error(request,"Your password must contain atleast one special character ")
                #      return redirect('register')
                try:
                    validate_password(password)
                        
                    User.objects.create_user(first_name=fname, last_name=lname ,username=username, email=email ,password=password)
                    messages.success(request,"Your account is successfully registered")
                    return redirect ('register')
                except ValidationError as e:   #if password is too common or don't contain 8 chars
                    for i in e.messages:
                        messages.error(request,i)
                    return redirect('register')
            
        else:
            
                messages.error(request,"Password and confirm password doesnot match")
                
                return redirect('register')
    return render(request ,'accounts/register.html')

def log_in(request):
    if request.method == 'POST':
        username=request.POST.get("username")
        password=request.POST.get("password")
        remember_me=request.POST.get("remember_me")

        if not User.objects.filter(username=username).exists():
            messages.error(request,"Username is not register yet")
            return redirect('login')

        user=authenticate(username=username ,password=password)
        if user is not None:
            login(request,user)
            if remember_me:
                 request.session.set_expiry(1200000)
            else:
                 request.session.set_expiry(0)


            next=request.POST.get("next" , "")  #/menu/

            return redirect(next if next else "index")
              
        else:
            messages.error(request,"Password invalid")
            return redirect('login')
        
    next=request.GET.get("next","") #/menu/
    return render(request ,'accounts/login.html',{"next":next})

def log_out(request):
     logout(request)
     return redirect('login')

@login_required(login_url='login')
def password_change(request):
     form=PasswordChangeForm(user=request.user ,data=request.POST) #user ma purnao password thiayo and data ma naya password
     if form.is_valid():
          form.save()
          return redirect('login')
     
     return render(request , 'accounts/password_change.html' ,{"form":form})