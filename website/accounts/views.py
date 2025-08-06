from django.shortcuts import render,redirect
from django.contrib import messages
from .forms import *
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
from django.shortcuts import render
from .models import *
# Create your views here.
def user_register(request):
    if request.method=='POST':
        form = UserRegister(request.POST)
        if form.is_valid():
            data=form.cleaned_data
            user=User.objects.create_user(username=data['username'],first_name=data['first_name'],
                                     last_name=data['last_name'],email=data['email'],
                                     password=data['pass_1'],)
            user.save()
        messages.success(request, 'شما ثبت نام کرده اید','success')
        return redirect('home:d')
    else:
        form = UserRegister()
    context={'form':form}
    return render(request,'accounts/register.html',context)

def user_login(request):
    if request.method=='POST':
        form=LoginForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user=authenticate(username=data['username'], password=data['password_1'], )
            if user is not None:
                login(request,user)
                messages.success(request,'you are login','success')
                return redirect('home:d')
            else:
                messages.error(request, ' پسورد یا نام کابری اشتباه است','danger')
    else:
        form=LoginForm()
    return render(request,'accounts/login.html',{'form':form})

def user_logout(request):
    logout(request)
    messages.success(request, 'you are logout','success')
    return redirect('home:d')

def user_profile(request):
    profile=Profile.objects.get(user_id=request.user.id)
    return render(request,'accounts/profile.html',{'profile':profile})


def update_profile(request):
    if request.method=='POST':
        user_form=UserUpdateForm(request.POST,instance=request.user)
        profile_form=ProfileUpdateForm(request.POST,instance=request.user.profile)
        if user_form and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request,'update successfully')
            return redirect('accounts:profile')
    else:
        user_form=UserUpdateForm(instance=request.user)
        profile_form=ProfileUpdateForm(instance=request.user.profile)
    return render(request,'accounts/update.html',{'user_form':user_form,'profile_form':profile_form})

