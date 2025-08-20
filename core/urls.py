# core/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api_views import (
    ProdutoViewSet, CategoriaViewSet,
    UnidadeMedidaViewSet, MovimentacaoEstoqueViewSet
)

router = DefaultRouter()
router.register(r'produtos', ProdutoViewSet)
router.register(r'categorias', CategoriaViewSet)
router.register(r'unidades', UnidadeMedidaViewSet)
router.register(r'movimentacoes', MovimentacaoEstoqueViewSet)

urlpatterns = [
    # Rotas HTML
    path('produtos/', views.produtos_list, name='produtos_list'),
    path('produtos/novo/', views.produto_create, name='produto_create'),
    # Rotas da API
    path('api/', include(router.urls)),  # Agora a API está em /api
]


