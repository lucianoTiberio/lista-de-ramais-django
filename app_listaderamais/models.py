from django.db import models

class ListaDeRamaisModel(models.Model):
    nome = models.CharField(max_length=100,unique=True, verbose_name="Nome")
    email = models.EmailField(verbose_name="E-mail")
    ramal = models.CharField(max_length=100, verbose_name="Ramal")
    setor = models.CharField(max_length=100, verbose_name="Setor")
    filial = models.CharField(max_length=100, verbose_name="Filial")
    data_criacao = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")

    class Meta:
        verbose_name_plural = "Lista de Ramais"
        ordering = ['filial']

    def __str__(self):
        return self.nome
