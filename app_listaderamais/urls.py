from django.urls import path
from django.contrib.auth import views as auth_views
from .views import cadastrar_funcionario, home, excluir_cadastro, editar_cadastro

# O Django procura exatamente por essa variável 'urlpatterns'
urlpatterns = [
# Rotas de Autenticação (Login e Logout)
    path('login/', auth_views.LoginView.as_view(template_name='app_listaderamais/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('cadastrar/', cadastrar_funcionario, name='cadastrar_funcionario'),
    path('ramais/', home, name='home'),
    path('excluir/<int:id_funcionario>/', excluir_cadastro, name='excluir_cadastro'),
    path('editar/<int:id_funcionario>/', editar_cadastro, name='editar_cadastro'),
]