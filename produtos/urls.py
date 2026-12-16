from django.urls import path
from . import views

urlpatterns = [
    path('visualizar/', views.visualizar_produtos, name="visualizar"),
    path('cadastrar/', views.cadastrar_produto, name="cadastrar"),
    path('atualizar/<int:id>', views.atualizar_produto, name="atualizar"),
    path('deletar/<int:id>', views.deletar_produto, name="deletar"),
]