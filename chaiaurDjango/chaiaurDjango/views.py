from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    #return HttpResponse("Hello, welcome to Chaiaur Django!")
    return render(request, 'website/index.html')


def about(request):
    return HttpResponse("This is the about page of Chaiaur Django.")

def contact(request):
    return HttpResponse("This is the contact page of Chaiaur Django.")
