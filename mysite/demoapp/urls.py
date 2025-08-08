
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('index',views.homePage,name='index'),
    path('aboutus',views.aboutUs,name='aboutus'),
    path('Service Page',views.Service,name='Service Page'),
    path('Contact Page',views.Service,name='Contact Page'),
    path('add',views.addition, name='add'),
]
