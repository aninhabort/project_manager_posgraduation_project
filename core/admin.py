from django.contrib import admin
from .models import Project, Task

# Register your models here.


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """
    Customização do Admin para o modelo Project.
    """
    # Colunas exibidas na lista de projetos
    list_display = ('name', 'status', 'start_date', 'end_date', 'created_at')

    # Campos pelos quais é possível pesquisar
    search_fields = ('name', 'description')

    # Filtros laterais
    list_filter = ('status', 'start_date', 'created_at')

    # Campos com datepicker
    date_hierarchy = 'start_date'

    # Campos editáveis na lista
    list_editable = ('status',)

    # Configuração de campos no formulário de edição
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('name', 'description', 'status')
        }),
        ('Datas', {
            'fields': ('start_date', 'end_date')
        }),
        ('Colaboradores', {
            'fields': ('collaborators',)
        }),
    )

    # Filtro horizontal para ManyToMany
    filter_horizontal = ('collaborators',)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    """
    Customização do Admin para o modelo Task.
    """
    # Colunas exibidas na lista de tarefas
    list_display = (
        'title', 'project', 'status', 'priority', 'assigned_to',
        'due_date', 'created_at'
    )

    # Campos pelos quais é possível pesquisar
    search_fields = ('title', 'description', 'project__name')

    # Filtros laterais
    list_filter = ('status', 'priority', 'project', 'created_at')

    # Campos com datepicker
    date_hierarchy = 'created_at'

    # Campos editáveis na lista
    list_editable = ('status', 'priority')

    # Configuração de campos no formulário de edição
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('title', 'description', 'project')
        }),
        ('Status e Prioridade', {
            'fields': ('status', 'priority')
        }),
        ('Atribuição', {
            'fields': ('assigned_to', 'due_date')
        }),
    )

    # Link para o projeto na lista
    list_select_related = ('project', 'assigned_to')
