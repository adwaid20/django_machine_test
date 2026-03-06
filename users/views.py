from django.shortcuts import render,redirect
from django.forms import Form
from django.contrib import messages
from django.contrib.auth import get_user_model, login,logout
from django.contrib.auth.forms import AuthenticationForm
from django.template.context_processors import request

from .forms import CustomuserForm
# from .models import User




# Create your views here.
User=get_user_model()


def home(request):
    return render(request,'home.html')

def Signup(request):
    if request.method=='POST':
        form=CustomuserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('Signup')
        else:
            messages.error(request,"form invaslid")

    else:
        form=CustomuserForm()

    return render(request,'Signup.html',{'form':form})

def login_view(request):
    if request.method=='POST':
        form=AuthenticationForm(request,data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect('home')
    else:
        form=AuthenticationForm(request.POST)
    
    return render(request,'login.html',{'form':form})

def logout_view(request):
    logout(request)
    return redirect('Signup')
