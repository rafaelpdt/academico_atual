from django.shortcuts import render
from . models import*


def cidade(request):
    cidades = {
        'cidades':Cidade.objects.all()
        }
    return render(request, "Cidade/cidade.html", cidades)

def ocupacao(request):
    ocupacoes = {
        'ocupacoes':Ocupacao.objects.all()
        }
    return render(request, "Ocupacao/ocupacao.html", ocupacoes)

def pessoa(request):
    pessoas = {
        'pessoas':Pessoas.objects.all()
        }
    return render(request, "Pessoas/pessoas.html", pessoas)

def curso(request):
    cursos = {
        'cursos':Cursos.objects.all()
        }
    return render(request, "Cursos/cursos.html", cursos)

def disciplina(request):
    disciplinas = {
        'disciplinas':Disciplina.objects.all()
        }
    return render(request, "Disciplinas/disciplinas.html", disciplinas)

def matricula(request):
    matriculas = {
        'matriculas':Matricula.objects.all()
        }
    return render(request, "Matricula/matricula.html", matriculas)

def instituicao(request):
    instituicoes = {
        'instituicoes':Instituicao.objects.all()
        }
    return render(request, "Instituicao/instituicao.html", instituicoes)

def turma(request):
    turmas = {
        'turmas':Turmas.objects.all()
        }
    return render(request, "Turmas/turmas.html", turmas)

def tipo_ava(request):
    tipo_avaliacoes = {
        'tipo_avaliacoes':Tipo_Aval.objects.all()
        }
    return render(request, "TipoAva/tipoava.html", tipo_avaliacoes)

def avaliacao(request):
    avaliacoes = {
        'avaliacoes':Avaliacao.objects.all()
        }
    return render(request, "Avaliacao/avaliacao.html", avaliacoes)

def area(request):
    areas = {
        'areas':Areas.objects.all()
        }
    return render(request, "Areas/areas.html", areas)

def dis_cur(request):
    dis_cursos = {
        'dis_cursos':Disc_Curso.objects.all()
        }
    return render(request, "Dis_Cur/dis_cur.html", dis_cursos)

def frequencia(request):
    frequencias = {
        'frequencias':Frequencia.objects.all()
        }
    return render(request, "Frequencia/frequencia.html", frequencias)

def ocorrencia(request):
    ocorrencias = {
        'ocorrencias':Ocorrencias.objects.all()
        }
    return render(request, "Ocorrencia/ocorrencia.html", ocorrencias)

def turno(request):
    turnos = Turnos.objects.all()
    return render(request, "Turnos/turno.html", {'turnos': turnos})


