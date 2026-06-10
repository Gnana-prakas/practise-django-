from django.urls import path
from . import views

urlpatterns = [
   
    path('',views.posts_func,name ="posts"),
    path('<slug:slug>',views.posts_page,name ="page"),
    
]
