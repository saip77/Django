from django.shortcuts import render, HttpResponse
from .models import Todo
# Create your views here.

def home(req):
    return render(req, "myapp/home.html")

def todos(req):
    todos = Todo.objects.all()
    return render(req, "myapp/todos.html", {"todos": todos})