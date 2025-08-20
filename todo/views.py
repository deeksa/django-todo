from django.shortcuts import render,redirect

from  .models import *
from django.http import HttpResponse,JsonResponse
# Create your views here.
def todo(request):
    tasks=todoItems.objects.all()
    return render(request, 'todo form.html',{"tasks":tasks})
def InsertTodo(request):
    if request.method == 'POST':
        title = request.POST['title']

        todoItems.objects.create(title=title)
        tasks = todoItems.objects.all()
        return redirect('home')
