from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def about(request):
    name = "John Doe"
    result = "<h1>This is the about page for {}</h1>".format(name)
    return HttpResponse(result)

def home(request):
    return render(request, 'home.html')

def index(request):
    return render(request, 'index.html')