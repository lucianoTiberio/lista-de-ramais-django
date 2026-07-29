from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .models import ListaDeRamaisModel
from .forms import ListaDeRamaisForm
from django.core.paginator import Paginator
from django.db.models import Q
import logging
logger = logging.getLogger(__name__)


#Função reponsavel por cadastrar o ramal do novo colaborador
@login_required
def cadastrar_funcionario(request):
    if request.method == 'POST':
        form = ListaDeRamaisForm(request.POST)
        if form.is_valid():
            novo_funcionario = form.save()
            nome_funcionario = novo_funcionario.nome
            usuario_logado = request.user.username
            logger.info(f'Funcionário "{nome_funcionario}" foi Criado por "{usuario_logado}".')
            return redirect('cadastrar_funcionario')
    else:
        form = ListaDeRamaisForm()
    context = {'form': form}
    return render(request, 'app_listaderamais/cadastrar_funcionario.html', context)

#Função principal, responsavel por exibir, filtrar e paginação,
#no arquivo home.html ficam é onde ficam as funções de editar e excluir de acordo com cada usuario listado
#Porem essas funções so aparecem se o usuario estiver logado como administrador
def home(request):
    termo_pesquisa = request.GET.get('pesquisa', '')
    lista_funcionarios = ListaDeRamaisModel.objects.all()
    if termo_pesquisa:
        lista_funcionarios = lista_funcionarios.filter(
            Q(nome__icontains=termo_pesquisa) |
            Q(email__icontains=termo_pesquisa) |
            Q(ramal__icontains=termo_pesquisa) |
            Q(setor__icontains=termo_pesquisa) |
            Q(filial__icontains=termo_pesquisa)
        )
    paginator = Paginator(lista_funcionarios, 25)
    numero_da_pagina = request.GET.get('page')
    funcionarios_paginados = paginator.get_page(numero_da_pagina)
    context = {
        'funcionarios': funcionarios_paginados,
        'termo_pesquisa': termo_pesquisa
    }

    return render(request, 'app_listaderamais/home.html', context)

#função responsavel por excluir os cadastros não utilizados.
#aparece apenas se o usuario estiver logado
@login_required
def excluir_cadastro(request, id_funcionario):
    lista_funcionarios = get_object_or_404(ListaDeRamaisModel, id=id_funcionario)
    if request.method == 'POST':
        nome_funcionario = lista_funcionarios.nome
        usuario_logado = request.user.username
        lista_funcionarios.delete()
        logger.info(f'Funcionário "{nome_funcionario}" foi removido pelo usuário "{usuario_logado}".')
        return redirect('home')
    context = {'funcionarios': lista_funcionarios}
    return render(request, 'app_listaderamais/excluir_funcionario.html', context)

#função responsavel por editar os cadastros não utilizados.
#aparece apenas se o usuario estiver logado
@login_required
def editar_cadastro(request, id_funcionario):
    lista_funcionarios = get_object_or_404(ListaDeRamaisModel, id=id_funcionario)
    if request.method == 'POST':
        form = ListaDeRamaisForm(request.POST, instance=lista_funcionarios)
        if form.is_valid():
            form.save()
            nome_funcionario = lista_funcionarios.nome
            usuario_logado = request.user.username
            logger.info(f'Funcionário "{nome_funcionario}" foi editado por "{usuario_logado}".')
            return redirect('home')
    else:
        form = ListaDeRamaisForm(instance=lista_funcionarios)
    context = {
        'form': form,
        'funcionarios': lista_funcionarios}
    return render(request, 'app_listaderamais/editar_funcionario.html', context)
