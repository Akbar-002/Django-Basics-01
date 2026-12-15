from django.http import HttpResponse
from django.shortcuts import render
from.models import  New

# Create your views here.

def home(request):
    x=New.objects.all()
    return render(request,'index.html',{'x':x})

def about(request):
    return HttpResponse("About Page")
