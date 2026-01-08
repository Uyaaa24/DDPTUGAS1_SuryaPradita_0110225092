from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

# Create your views here.
def surya(request):
    return HttpResponse("surya")

def index(request):
    return render(request, 'index.html')

def galleri(request):
    return render(request, 'galleri.html')

def about(request):
    return render(request, 'about.html')