from django.shortcuts import render, redirect
from .models import Agenda

# Create your views here.

def index(request):
    dados = Agenda.listar()
    return render(request, 'index.html', {'dados':dados})

def adicionar(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        numero = request.POST.get('numero')
        Agenda.novo(nome, numero)
        return redirect('index')
    
    return render(request, 'adicionar.html')

def excluir(request, id):
    Agenda.deletar(id)
    return redirect('index')

def editar(request, id):
    dados = Agenda.objects.get(id=id)
    if request.method == 'POST':
        nome = request.POST.get('nome')
        numero = request.POST.get('numero')
        Agenda.editar(nome, numero, id)
        return redirect('index')
    return render(request, 'editar.html', {'dados':dados})