from django.contrib import admin

from .models import Aluno, Curso, Produto


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'sobrenome', 'email']
    search_fields = ['nome', 'sobrenome']


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'descricao_curta']
    filter_horizontal = ['alunos']  # Interface amigável para muitos-para-muitos

    def descricao_curta(self, obj):
        return obj.descricao[:50] + '...' if len(obj.descricao) > 50 else obj.descricao


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'preco', 'validade']
    list_filter = ['validade']