from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def hello_name(request):
    return HttpResponse('<h1>Hello, Maksym!</h1>')