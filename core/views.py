# core/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Produto, Categoria, UnidadeMedida, MovimentacaoEstoque
from .forms import ProdutoForm
from rest_framework import viewsets
from .serializers import (
    ProdutoSerializer, CategoriaSerializer,
    UnidadeMedidaSerializer, MovimentacaoEstoqueSerializer
)

def produtos_list(request):
    produtos = Produto.objects.all()
    return render(request, 'core/produtos_list.html', {'produtos': produtos})

def produto_create(request):
    form = ProdutoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('produtos_list')
    return render(request, 'core/produto_form.html', {'form': form})

