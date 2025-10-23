from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_alunos, name='lista_alunos'),
    path('novo/', views.novo_aluno, name='novo_aluno'),
    path('<int:id>/', views.atualizar_aluno, name='atualizar_aluno'),
    path('<int:id>/delete/', views.deletar_aluno, name='deletar_aluno'),
]