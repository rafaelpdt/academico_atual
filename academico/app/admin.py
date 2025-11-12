from django.contrib import admin
from app.models import *


class OcupacaoInline(admin.TabularInline):
    model = Ocupacao
    extra = 1

class PessoasAdmin(admin.ModelAdmin):
    list_display = ('ocupacao',)
    search_fields = ('ocupacao',)
    inlines = [OcupacaoInline]

admin.site.register(Ocupacao)
admin.site.register(Pessoas,PessoasAdmin)


admin.site.register(Cidade)
admin.site.register(Instituicao)
admin.site.register(Areas)
admin.site.register(Cursos)
admin.site.register(Turnos)
admin.site.register(Disciplina)
admin.site.register(Matricula)
admin.site.register(Tipo_Aval)
admin.site.register(Avaliacao)
admin.site.register(Frequencia)
admin.site.register(Turmas)
admin.site.register(Ocorrencias)
admin.site.register(Disc_Curso)



