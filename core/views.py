from django.shortcuts import render, get_object_or_404
from .models import Project, Task

# Create your views here.


def home(request):
    """
    Página inicial - lista todos os projetos.
    """
    projects = Project.objects.all().prefetch_related('collaborators', 'tasks')

    context = {
        'projects': projects,
        'total_projects': projects.count(),
    }

    return render(request, 'core/project_list.html', context)


def project_detail(request, project_id):
    """
    Página de detalhes de um projeto específico.
    Mostra informações do projeto e suas tarefas.
    """
    project = get_object_or_404(
        Project.objects.prefetch_related('tasks', 'collaborators'),
        id=project_id
    )
    tasks = project.tasks.all()

    context = {
        'project': project,
        'tasks': tasks,
    }

    return render(request, 'core/project_detail.html', context)


def task_list(request):
    """
    Página que lista todas as tarefas.
    """
    tasks = Task.objects.all().select_related('project', 'assigned_to')

    context = {
        'tasks': tasks,
        'total_tasks': tasks.count(),
    }

    return render(request, 'core/task_list.html', context)
