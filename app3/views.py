from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

def app3(request):
    return HttpResponse("<h1>Hola Mundo desde app3</h1>")