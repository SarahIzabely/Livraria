from django.contrib import admin
from django.urls import path
from .views import livro_criar, livro_editar, livro_remover, livro_listar, livro_detalhe, index
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',index,name='index'),
    path('livro/',livro_criar,name='livro_criar'),
    path('livro/editar/<int:id>/',livro_editar, name='livro_editar'),
    path('livro/remover/<int:id>/',livro_remover,name='livro_remover'),
    path('livro/listar',livro_listar,name='livro_listar'),
     path('livro/<int:id>/', livro_detalhe, name='livro_detalhe'),
]