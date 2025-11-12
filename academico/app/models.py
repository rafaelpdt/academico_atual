from django.db import models

class Cidade(models.Model):
    cidade = models.CharField(max_length=100, verbose_name="Cidade")
    uf = models.CharField(max_length=2, verbose_name="UF")

    def __str__(self):
        return f"{self.cidade}, {self.uf}"


class Ocupacao(models.Model):
    ocupacao = models.CharField(max_length=100, verbose_name="Ocupação")
    nome_pessoa = models.ForeignKey("Pessoas", on_delete=models.CASCADE, related_name="ocupacoes", verbose_name="Pessoa")

    def __str__(self):
        return self.ocupacao


class Pessoas(models.Model):
    nome_pessoa = models.CharField(max_length=100, verbose_name="Nome da Pessoa")
    nome_pai = models.CharField(max_length=100, verbose_name="Nome do Pai")
    nome_mae = models.CharField(max_length=100, verbose_name="Nome da Mãe")
    cpf = models.CharField(max_length=11, unique=True, verbose_name="CPF")
    data_nasc = models.DateField(max_length=8, verbose_name="Data de Nascimento")
    email = models.CharField(max_length=100, verbose_name="E-mail")
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE, verbose_name="Cidade")
    ocupacao = models.ForeignKey(Ocupacao, on_delete=models.CASCADE, verbose_name="Ocupação")

    def __str__(self):
        return self.nome_pessoa


class Instituicao(models.Model):
    nome_instituicao = models.CharField(max_length=100, verbose_name="Nome da Instituição")
    site = models.CharField(max_length=100, verbose_name="Site")
    telefone = models.CharField(max_length=11, verbose_name="Telefone")

    def __str__(self):
        return self.nome_instituicao


class Areas(models.Model):
    nome_areas = models.CharField(max_length=100, verbose_name="Nome da Área")

    def __str__(self):
        return self.nome_areas


class Cursos(models.Model):
    nome_cursos = models.CharField(max_length=100, verbose_name="Nome do Curso")
    carga_hora_tot = models.CharField(max_length=100, verbose_name="Carga Horária Total")
    duracao_meses = models.CharField(max_length=100, verbose_name="Duração (meses)")
    nome_areas = models.ForeignKey(Areas, on_delete=models.CASCADE, verbose_name="Área")
    nome_instituicao = models.ForeignKey(Instituicao, on_delete=models.CASCADE, verbose_name="Instituição")

    def __str__(self):
        return self.nome_cursos


class Turnos(models.Model):
    turno = models.CharField(max_length=100, verbose_name="Turno")

    def __str__(self):
        return self.turno


class Disciplina(models.Model):
    nome_disciplina = models.CharField(max_length=100, verbose_name="Nome da Disciplina")
    nome_areas = models.ForeignKey(Areas, on_delete=models.CASCADE, verbose_name="Área")

    def __str__(self):
        return self.nome_disciplina


class Matricula(models.Model):
    nome_instituicao = models.ForeignKey(Instituicao, on_delete=models.CASCADE, verbose_name="Instituição")
    nome_cursos = models.ForeignKey(Cursos, on_delete=models.CASCADE, verbose_name="Curso")
    nome_pessoa = models.ForeignKey(Pessoas, on_delete=models.CASCADE, verbose_name="Pessoa")
    data_inicio = models.DateField(max_length=8, verbose_name="Data de Início")
    data_prev_term = models.DateField(max_length=8, verbose_name="Data Prevista de Término")

    def __str__(self):
        return f"{self.nome_instituicao}, {self.nome_pessoa}"


class Tipo_Aval(models.Model):
    tipo_avaliacao = models.CharField(max_length=100, verbose_name="Tipo de Avaliação")

    def __str__(self):
        return self.tipo_avaliacao


class Avaliacao(models.Model):
    descricao = models.CharField(max_length=150, verbose_name="Descrição")
    nome_cursos = models.ForeignKey(Cursos, on_delete=models.CASCADE, verbose_name="Curso")
    nome_disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, verbose_name="Disciplina")
    tipo_avaliacao = models.ForeignKey(Tipo_Aval, on_delete=models.CASCADE, verbose_name="Tipo de Avaliação")

    def __str__(self):
        return self.descricao


class Frequencia(models.Model):
    nome_cursos = models.ForeignKey(Cursos, on_delete=models.CASCADE, verbose_name="Curso")
    nome_disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, verbose_name="Disciplina")
    num_faltas = models.CharField(max_length=10, verbose_name="Número de Faltas")

    def __str__(self):
        return f"{self.num_faltas}, {self.nome_disciplina}"


class Turmas(models.Model):
    nome_turma = models.CharField(max_length=100, verbose_name="Nome da Turma")
    periodo_semestre = models.CharField(max_length=100, verbose_name="Período/Semestre")

    def __str__(self):
        return self.nome_turma


class Ocorrencias(models.Model):
    descricao = models.CharField(max_length=100, verbose_name="Descrição")
    data = models.DateField(max_length=100, verbose_name="Data")
    nome_cursos = models.ForeignKey(Cursos, on_delete=models.CASCADE, verbose_name="Curso")
    nome_disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, verbose_name="Disciplina")
    nome_pessoa = models.ForeignKey(Pessoas, on_delete=models.CASCADE, verbose_name="Pessoa")

    def __str__(self):
        return f"{self.nome_pessoa}, {self.descricao}"


class Disc_Curso(models.Model):
    nome_disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE, verbose_name="Disciplina")
    carga_hor = models.CharField(max_length=100, verbose_name="Carga Horária")
    nome_cursos = models.ForeignKey(Cursos, on_delete=models.CASCADE, verbose_name="Curso")
    turno = models.ForeignKey(Turnos, on_delete=models.CASCADE, verbose_name="Turno")

    def __str__(self):
        return f"{self.nome_disciplina}, {self.nome_cursos}"
