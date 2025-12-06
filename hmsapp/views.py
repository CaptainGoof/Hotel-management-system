from django.shortcuts import render
from django.template.context_processors import request

# Create your views here.

def test(request):
    print("hello")
    return render(request, 'home.html')

def dashboard(request):
    return render(request, 'dashboard.html')

def rooms(request):
    return render(request, 'rooms.html')
def create(request):
   
    return render(request, 'create.html')
def create1(request):
    return render(request, 'create1.html')
def page(request):
    return render(request, 'page.html')
def page1(request):
    return render(request, 'page1.html')
def page2(request):
    return render(request, 'page2.html')
