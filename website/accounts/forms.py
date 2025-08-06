from django import forms
from django.contrib.auth.models import User
from .models import *
class UserRegister(forms.Form):
    username=forms.CharField(max_length=50)
    first_name = forms.CharField(max_length=50)
    last_name = forms.CharField(max_length=50)
    email = forms.EmailField()
    pass_1 = forms.CharField(max_length=50)
    pass_2 = forms.CharField(max_length=50)

    def clean_username(self):
        user=self.cleaned_data['username']
        if User.objects.filter(username=user).exists():
            raise forms.ValidationError('your username is *****')

        return user


class LoginForm(forms.Form):
    username = forms.CharField(max_length=50)
    password_1 = forms.CharField(max_length=50)


class UserUpdateForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['email','first_name','last_name']
class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['phone','address']