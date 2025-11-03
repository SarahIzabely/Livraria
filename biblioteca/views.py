from django.shortcuts import render,get_object_or_404,redirect
from .models import Livro
from .forms import LivroForm

# Create your views here.
def index(request):
    total_livros = Livro.objects.count()
    context = {
        'total_livros': total_livros,
    }
    return render(request, "livros/index.html", context)

def livro_editar(request,id):
    livro = get_object_or_404(Livro,id=id)

    if request.method == 'POST':
        form = LivroForm(request.POST,request.FILES,instance=livro)

        if form.is_valid():
            form.save()
            return redirect('livro_listar')
    else:
        form = LivroForm(instance=livro)

    return render(request,'livros/form.html',{'form':form})


def livro_remover(request, id):
    livro = get_object_or_404(Livro, id=id)
    livro.delete()
    return redirect('livro_listar')


def livro_criar(request):
    if request.method == 'POST':
        form = LivroForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            form = LivroForm()
    else:
        form = LivroForm()

    return render(request, "livros/form.html", {'form': form})


def livro_listar(request):
    livros = Livro.objects.all()
    context ={
        'livros':livros
    }
    return render(request, "livros/livros.html",context)

def livro_detalhe(request, id):
    livro = get_object_or_404(Livro, id=id)
    context = {
        'livro': livro
    }
    return render(request, "livros/livro_detalhe.html", context)
