from escola import views
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('alunos/', views.lista_alunos, name='lista_alunos'),
    path('cursos/', views.lista_cursos, name='lista_cursos'),
    path('produto/novo/', views.produto_new, name='produto_new'),
    path('produtos/', views.lista_produtos, name='lista_produtos'),
]

