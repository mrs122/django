from django.shortcuts import render
from django.shortcuts import HttpResponse
# Create your views here.

def d(request):
    return render(request,'home/home.html')
