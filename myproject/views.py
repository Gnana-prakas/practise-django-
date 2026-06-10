
from django.shortcuts import render
def homepage(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")











#from django.http import HttpResponse
#def homepage(request):
    #return HttpResponse("hi this is home page")
#def about(request):
    #return HttpResponse("this is about page")