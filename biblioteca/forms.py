from django.forms import ModelForm
from django import forms
from .models import Livro

class LivroForm(ModelForm):

    class Meta:
        model = Livro
        fields = '__all__'
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control'}),
            'autor': forms.TextInput(attrs={'class': 'form-control'}),
            'data_publicacao': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'editora': forms.TextInput(attrs={'class': 'form-control'}),
            'capa': forms.ClearableFileInput(attrs={'class': 'form-control-file'}),
        }