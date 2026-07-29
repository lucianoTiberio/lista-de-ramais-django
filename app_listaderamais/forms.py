from django import forms
from .models import ListaDeRamaisModel

class ListaDeRamaisForm(forms.ModelForm):
    class Meta:
        model = ListaDeRamaisModel
        fields = ['nome','email','ramal','setor','filial']

        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.TextInput(attrs={'class': 'form-control'}),
            'ramal': forms.TextInput(attrs={'class': 'form-control'}),
            'setor': forms.TextInput(attrs={'class': 'form-control'}),
            'filial': forms.TextInput(attrs={'class': 'form-control'}),
        }