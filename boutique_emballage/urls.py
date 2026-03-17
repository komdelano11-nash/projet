from django.urls import path
from . import views
from django.http import HttpResponse
from django.shortcuts import render


app_name= "boutique_emballage"
def index(request):
    return render (request, "index.html")


urlpatterns = [
    
    path("", views.index, name="index"),
    path("home/", views.home, name="home"),
    path("produits/", views.produits, name="produits"),

] 