from django.urls import path,include
from . import  views

urlpatterns = [
path('', views.todo, name='home'),
path('add/', views.InsertTodo, name='home1')

]

