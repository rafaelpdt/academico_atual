"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='index'),
    path('cidade/', cidade, name='cidades'),
    path('ocupacao/', ocupacao, name='ocupacoes'),
    path('pessoas/', pessoa, name='pessoas'),
    path('cursos/', curso, name='cursos'),
    path('disciplinas/', disciplina, name='disciplinas'),
    path('matricula/', matricula, name='matricula'),
    path('instituicao/', instituicao, name='instituicoes'),
    path('turmas/', turma, name='turmas'),
    path('tipoava/', tipo_ava, name='tipo_avaliacoes'),
    path('avaliacao/', avaliacao, name='avaliacoes'),
    path('areas/', area, name='areas'),
    path('dis_cur/', dis_cur, name='dis_cursos'),
    path('frequencia/', frequencia, name='frequencia'),
    path('ocorrencia/', ocorrencia, name='ocorrencia'),
    path('turno/', turno, name='turno'),
]
