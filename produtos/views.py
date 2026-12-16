from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from .models import Produto

# Create your views here.
def visualizar_produtos(request):
    if request.method == "GET":
        produtos = Produto.objects.all()
        return render(request, "visualizar_produtos.html", {"produtos": produtos})

def cadastrar_produto(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        preco = float(request.POST.get("preco"))


        if not nome.strip() or preco <= 0:
            messages.error(request, "Erro, dados inválidos.")
            return redirect("visualizar")

        produto = Produto(nome=nome, preco=preco)
        produto.save()

        messages.success(request, "Sucesso, produto cadastrado!")
        return redirect("visualizar")

def atualizar_produto(request, id):
    nome = request.POST.get("nome")
    preco = request.POST.get("preco")

    if not nome or not nome.strip() or not preco: 
        messages.error(request, "Erro, dados inválidos.")
        return redirect("visualizar")

    if float(preco) <= 0:
        messages.error(request, "Erro, preço negativo.")
        return redirect("visualizar")
    
    produto = Produto.objects.get(id=id)

    produto.nome = nome
    produto.preco = preco

    produto.save()

    messages.success(request, "Sucesso, produto atualizado!")
    return redirect("visualizar")

def deletar_produto(request, id):
    produto = Produto.objects.get(id=id)

    produto.delete() 

    messages.success(request, "Sucesso, produto deletado!")
    return redirect("visualizar")