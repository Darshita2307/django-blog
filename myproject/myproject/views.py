# from django.http import HttpResponse
from django.shortcuts import render

def homepage(request):
    # return HttpResponse("I am at HOme")
    return render(request,'home.html')

def about(request):
    # return HttpResponse("I am ta about")
    return render(request,'about.html')