from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_de_tareas, name='lista_tareas')
]