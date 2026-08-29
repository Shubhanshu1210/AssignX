from django.urls import path
from . import views 
from . views import contact_view

urlpatterns = [
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),
    path('details/', views.details, name='details'),
    path('contactus/', views.contactus, name='contactus'),
    path('chat/', views.chat, name='chat'),
    path('joinus/', views.joinus, name='joinus'),
    path('Sorry/', views.toby, name='toby'),  
    ]