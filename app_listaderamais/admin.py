from django.contrib import admin
from .models import ListaDeRamaisModel

@admin.register(ListaDeRamaisModel)
class ListaDeRamaisModelAdmin(admin.ModelAdmin):

    list_display = ('nome','email','ramal','setor','filial')

    search_fields = ('nome','email','ramal','setor','filial')

