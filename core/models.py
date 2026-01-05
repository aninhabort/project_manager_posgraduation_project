from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Project(models.Model):
    """
    Modelo que representa um Projeto.
    Um projeto pode ter várias tarefas associadas.
    """
    # Status possíveis para o projeto
    STATUS_CHOICES = [
        ('PLANEJAMENTO', 'Planejamento'),
        ('EM_ANDAMENTO', 'Em Andamento'),
        ('CONCLUIDO', 'Concluído'),
        ('CANCELADO', 'Cancelado'),
    ]

    # Campos do projeto
    name = models.CharField('Nome', max_length=200)
    description = models.TextField('Descrição')
    status = models.CharField(
        'Status',
        max_length=20,
        choices=STATUS_CHOICES,
        default='PLANEJAMENTO'
    )
    start_date = models.DateField('Data de Início')
    end_date = models.DateField('Data de Término', null=True, blank=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)

    # Relacionamento com colaboradores (usuários)
    collaborators = models.ManyToManyField(
        User,
        verbose_name='Colaboradores',
        related_name='projects',
        blank=True
    )

    class Meta:
        verbose_name = 'Projeto'
        verbose_name_plural = 'Projetos'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Task(models.Model):
    """
    Modelo que representa uma Tarefa.
    Cada tarefa pertence a um projeto e pode ser atribuída a um colaborador.
    """
    # Status possíveis para a tarefa
    STATUS_CHOICES = [
        ('PENDENTE', 'Pendente'),
        ('EM_PROGRESSO', 'Em Progresso'),
        ('CONCLUIDA', 'Concluída'),
        ('BLOQUEADA', 'Bloqueada'),
    ]

    # Prioridades possíveis
    PRIORITY_CHOICES = [
        ('BAIXA', 'Baixa'),
        ('MEDIA', 'Média'),
        ('ALTA', 'Alta'),
        ('URGENTE', 'Urgente'),
    ]

    # Campos da tarefa
    title = models.CharField('Título', max_length=200)
    description = models.TextField('Descrição', blank=True)
    status = models.CharField(
        'Status',
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDENTE'
    )
    priority = models.CharField(
        'Prioridade',
        max_length=20,
        choices=PRIORITY_CHOICES,
        default='MEDIA'
    )
    due_date = models.DateField('Data de Vencimento', null=True, blank=True)
    created_at = models.DateTimeField('Criado em', auto_now_add=True)
    updated_at = models.DateTimeField('Atualizado em', auto_now=True)

    # Relacionamentos
    project = models.ForeignKey(
        Project,
        verbose_name='Projeto',
        related_name='tasks',
        on_delete=models.CASCADE
    )
    assigned_to = models.ForeignKey(
        User,
        verbose_name='Atribuído a',
        related_name='tasks',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = 'Tarefa'
        verbose_name_plural = 'Tarefas'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.title} - {self.project.name}"
