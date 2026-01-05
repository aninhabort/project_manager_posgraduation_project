"""
Script para popular o banco de dados com dados de exemplo.
Execute: python manage.py shell < populate_db.py
Ou: python manage.py shell
     exec(open('populate_db.py').read())
"""

from django.contrib.auth.models import User
from core.models import Project, Task
from datetime import date

# Limpar dados existentes (cuidado em produção!)
print("Limpando dados existentes...")
Task.objects.all().delete()
Project.objects.all().delete()
User.objects.filter(is_superuser=False).delete()

# Criar usuários (colaboradores)
print("\nCriando usuários...")

users_data = [
    {
        'username': 'joao.silva',
        'first_name': 'João',
        'last_name': 'Silva',
        'email': 'joao@example.com'
    },
    {
        'username': 'maria.santos',
        'first_name': 'Maria',
        'last_name': 'Santos',
        'email': 'maria@example.com'
    },
    {
        'username': 'pedro.oliveira',
        'first_name': 'Pedro',
        'last_name': 'Oliveira',
        'email': 'pedro@example.com'
    },
    {
        'username': 'ana.costa',
        'first_name': 'Ana',
        'last_name': 'Costa',
        'email': 'ana@example.com'
    },
]

users = []
for user_data in users_data:
    user = User.objects.create_user(
        username=user_data['username'],
        password='senha123',  # Senha padrão para todos
        first_name=user_data['first_name'],
        last_name=user_data['last_name'],
        email=user_data['email']
    )
    users.append(user)
    print(f"  ✓ Criado: {user.get_full_name()} ({user.username})")

# Criar projetos
print("\nCriando projetos...")

project1 = Project.objects.create(
    name='Sistema de Vendas Online',
    description=(
        'Desenvolvimento de uma plataforma de e-commerce completa '
        'com carrinho de compras, pagamentos e gestão de estoque.'
    ),
    status='EM_ANDAMENTO',
    start_date=date(2026, 1, 1),
    end_date=date(2026, 6, 30)
)
project1.collaborators.set([users[0], users[1], users[2]])
print(f"  ✓ {project1.name}")

project2 = Project.objects.create(
    name='App Mobile de Delivery',
    description=(
        'Aplicativo móvel para delivery de comida com '
        'geolocalização e rastreamento em tempo real.'
    ),
    status='PLANEJAMENTO',
    start_date=date(2026, 2, 1),
    end_date=date(2026, 8, 31)
)
project2.collaborators.set([users[1], users[3]])
print(f"  ✓ {project2.name}")

project3 = Project.objects.create(
    name='Sistema de Gestão Escolar',
    description=(
        'Plataforma para gerenciamento de alunos, notas, '
        'frequência e comunicação com pais.'
    ),
    status='EM_ANDAMENTO',
    start_date=date(2025, 10, 1),
    end_date=date(2026, 3, 31)
)
project3.collaborators.set([users[0], users[2], users[3]])
print(f"  ✓ {project3.name}")

project4 = Project.objects.create(
    name='Portal de Notícias',
    description=(
        'Website de notícias com sistema de CMS, '
        'categorias e comentários.'
    ),
    status='CONCLUIDO',
    start_date=date(2025, 8, 1),
    end_date=date(2025, 12, 20)
)
project4.collaborators.set([users[2]])
print(f"  ✓ {project4.name}")

# Criar tarefas
print("\nCriando tarefas...")

tasks_data = [
    # Projeto 1 - Sistema de Vendas Online
    {
        'title': 'Criar modelo de dados',
        'description': (
            'Definir modelos de Produto, Categoria, '
            'Carrinho e Pedido'
        ),
        'project': project1,
        'status': 'CONCLUIDA',
        'priority': 'ALTA',
        'assigned_to': users[0],
        'due_date': date(2026, 1, 15)
    },
    {
        'title': 'Implementar carrinho de compras',
        'description': (
            'Desenvolver funcionalidade de adicionar/remover '
            'produtos do carrinho'
        ),
        'project': project1,
        'status': 'EM_PROGRESSO',
        'priority': 'ALTA',
        'assigned_to': users[1],
        'due_date': date(2026, 2, 15)
    },
    {
        'title': 'Integrar gateway de pagamento',
        'description': 'Implementar integração com Stripe/PayPal',
        'project': project1,
        'status': 'PENDENTE',
        'priority': 'URGENTE',
        'assigned_to': users[2],
        'due_date': date(2026, 3, 1)
    },
    {
        'title': 'Criar painel administrativo',
        'description': (
            'Desenvolver interface para gestão '
            'de produtos e pedidos'
        ),
        'project': project1,
        'status': 'PENDENTE',
        'priority': 'MEDIA',
        'assigned_to': users[0],
        'due_date': date(2026, 4, 1)
    },

    # Projeto 2 - App Mobile
    {
        'title': 'Design de telas',
        'description': 'Criar mockups de todas as telas do aplicativo',
        'project': project2,
        'status': 'EM_PROGRESSO',
        'priority': 'ALTA',
        'assigned_to': users[3],
        'due_date': date(2026, 2, 15)
    },
    {
        'title': 'Implementar autenticação',
        'description': 'Sistema de login e registro de usuários',
        'project': project2,
        'status': 'PENDENTE',
        'priority': 'ALTA',
        'assigned_to': users[1],
        'due_date': date(2026, 3, 1)
    },
    {
        'title': 'Integrar Google Maps',
        'description': 'Adicionar mapa e geolocalização',
        'project': project2,
        'status': 'PENDENTE',
        'priority': 'MEDIA',
        'assigned_to': None,
        'due_date': date(2026, 4, 1)
    },

    # Projeto 3 - Sistema Escolar
    {
        'title': 'Módulo de alunos',
        'description': 'Cadastro e gestão de alunos',
        'project': project3,
        'status': 'CONCLUIDA',
        'priority': 'ALTA',
        'assigned_to': users[0],
        'due_date': date(2025, 11, 30)
    },
    {
        'title': 'Sistema de notas',
        'description': 'Lançamento e cálculo de médias',
        'project': project3,
        'status': 'CONCLUIDA',
        'priority': 'ALTA',
        'assigned_to': users[2],
        'due_date': date(2025, 12, 15)
    },
    {
        'title': 'Portal do aluno',
        'description': 'Interface para alunos visualizarem notas e frequência',
        'project': project3,
        'status': 'EM_PROGRESSO',
        'priority': 'MEDIA',
        'assigned_to': users[3],
        'due_date': date(2026, 2, 28)
    },
    {
        'title': 'Sistema de mensagens',
        'description': 'Chat entre professores e pais',
        'project': project3,
        'status': 'BLOQUEADA',
        'priority': 'BAIXA',
        'assigned_to': users[0],
        'due_date': date(2026, 3, 15)
    },

    # Projeto 4 - Portal de Notícias
    {
        'title': 'CMS completo',
        'description': 'Sistema de gerenciamento de conteúdo',
        'project': project4,
        'status': 'CONCLUIDA',
        'priority': 'ALTA',
        'assigned_to': users[2],
        'due_date': date(2025, 10, 30)
    },
    {
        'title': 'Sistema de comentários',
        'description': 'Permitir comentários nas notícias',
        'project': project4,
        'status': 'CONCLUIDA',
        'priority': 'MEDIA',
        'assigned_to': users[2],
        'due_date': date(2025, 11, 15)
    },
]

for task_data in tasks_data:
    task = Task.objects.create(**task_data)
    assigned = (
        task.assigned_to.get_full_name()
        if task.assigned_to
        else "Não atribuído"
    )
    print(f"  ✓ {task.title} ({task.project.name}) - {assigned}")

# Resumo
print("\n" + "="*60)
print("RESUMO")
print("="*60)
print(f"Usuários criados: {User.objects.filter(is_superuser=False).count()}")
print(f"Projetos criados: {Project.objects.count()}")
print(f"Tarefas criadas: {Task.objects.count()}")
print("\n✅ Banco de dados populado com sucesso!")
print("\nCredenciais dos usuários:")
print("-" * 60)
for user in users:
    print(f"Username: {user.username:20} | Senha: senha123")
print("-" * 60)
print("\n💡 Dica: Você pode usar esses usuários para testar a API JWT")
print("   Exemplo: curl -X POST http://127.0.0.1:8000/api/token/ \\")
print(
    "            -d '{\"username\":\"joao.silva\", "
    "\"password\":\"senha123\"}'"
)
