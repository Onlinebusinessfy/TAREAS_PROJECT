from django.shortcuts import render
from .models import Tarea

# Create your views here.
def lista_de_tareas(request):
    tareas=Tarea.objects.all()
    return render(request, 'lista.html', {'tareas':tareas})