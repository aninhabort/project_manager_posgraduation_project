# Sistema de Gerenciamento de Projetos

Sistema web desenvolvido em Django para gerenciamento de projetos e tarefas de uma organização.

## � Documentação

- **[Guia Rápido](docs/QUICK_START.md)** - Comece aqui! Credenciais, URLs e testes rápidos
- **[Guia da API](docs/API_GUIDE.md)** - Documentação completa da API REST
- **[Arquitetura](docs/ARCHITECTURE.md)** - Conceitos técnicos e padrões implementados
- **[Resumo do Projeto](docs/PROJECT_SUMMARY.md)** - Checklist completo e estrutura

## �📋 Características

- **Gestão de Projetos**: Criar, visualizar e gerenciar projetos
- **Gestão de Tarefas**: Criar tarefas para cada projeto e atribuir a colaboradores
- **Painel Administrativo**: Interface customizada do Django Admin
- **API REST**: API completa para o modelo Project com autenticação JWT
- **Interface Web**: Páginas responsivas com Bootstrap 5

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 6.0
- **API**: Django REST Framework
- **Autenticação**: JWT (Simple JWT)
- **Frontend**: HTML + Bootstrap 5 (CDN)
- **Banco de Dados**: SQLite (desenvolvimento)

## 📦 Instalação

### 1. Clonar o repositório (se aplicável)

```bash
cd project_manager
```

### 2. Criar ambiente virtual

```bash
python -m venv venv
source venv/bin/activate  # No Windows: venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install django djangorestframework djangorestframework-simplejwt
```

### 4. Executar migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Criar superusuário

```bash
python manage.py createsuperuser
```

### 6. Executar servidor

```bash
python manage.py runserver
```

Acesse: http://127.0.0.1:8000/

## 🗂️ Estrutura do Projeto

```
project_manager/
├── core/                       # App principal
│   ├── models.py              # Modelos Project e Task
│   ├── admin.py               # Customização do Admin
│   ├── views.py               # Views para interface web
│   ├── api_views.py           # Views da API REST
│   ├── serializers.py         # Serializers para API
│   ├── urls.py                # URLs do app
│   └── templates/
│       └── core/
│           ├── base.html           # Template base
│           ├── project_list.html   # Lista de projetos
│           ├── project_detail.html # Detalhes do projeto
│           └── task_list.html      # Lista de tarefas
├── project_manager/
│   ├── settings.py            # Configurações
│   └── urls.py                # URLs principais
└── manage.py
```

## 📊 Modelos

### Project (Projeto)
- `name`: Nome do projeto
- `description`: Descrição
- `status`: Status (Planejamento, Em Andamento, Concluído, Cancelado)
- `start_date`: Data de início
- `end_date`: Data de término
- `collaborators`: Colaboradores (relação Many-to-Many com User)

### Task (Tarefa)
- `title`: Título da tarefa
- `description`: Descrição
- `status`: Status (Pendente, Em Progresso, Concluída, Bloqueada)
- `priority`: Prioridade (Baixa, Média, Alta, Urgente)
- `due_date`: Data de vencimento
- `project`: Projeto relacionado (ForeignKey)
- `assigned_to`: Colaborador atribuído (ForeignKey para User)

## 🌐 URLs Disponíveis

### Interface Web
- `/` - Lista de projetos
- `/project/<id>/` - Detalhes do projeto
- `/tasks/` - Lista de tarefas
- `/admin/` - Painel administrativo

### API REST
- `/api/` - Status da API
- `/api/projects/` - Listar/Criar projetos (GET/POST)
- `/api/projects/<id>/` - Visualizar/Editar/Deletar projeto (GET/PUT/DELETE)
- `/api/token/` - Obter token JWT (POST)
- `/api/token/refresh/` - Renovar token JWT (POST)

## 🔐 Autenticação API

### 1. Obter Token JWT

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "seu_usuario", "password": "sua_senha"}'
```

Resposta:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### 2. Usar o Token

```bash
curl -X GET http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGc..."
```

### 3. Criar um Projeto

```bash
curl -X POST http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer SEU_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Novo Projeto",
    "description": "Descrição do projeto",
    "status": "PLANEJAMENTO",
    "start_date": "2026-01-15"
  }'
```

## 👨‍💼 Django Admin

O painel administrativo está customizado com:

- **list_display**: Colunas exibidas na listagem
- **search_fields**: Campos de busca
- **list_filter**: Filtros laterais
- **list_editable**: Campos editáveis direto na lista

Acesse em: http://127.0.0.1:8000/admin/

## 📝 Exemplos de Uso

### Criar Usuários (Colaboradores)
1. Acesse o Admin: `/admin/`
2. Vá em "Usuários" > "Adicionar usuário"
3. Preencha username e senha
4. Salve e adicione informações adicionais

### Criar Projeto
1. Acesse o Admin: `/admin/`
2. Vá em "Projetos" > "Adicionar projeto"
3. Preencha os campos e adicione colaboradores
4. Salve

### Criar Tarefas
1. Acesse o Admin: `/admin/`
2. Vá em "Tarefas" > "Adicionar tarefa"
3. Selecione o projeto e atribua a um colaborador
4. Defina prioridade e status
5. Salve

## 🎨 Padrão MVT (Model-View-Template)

Este projeto segue o padrão MVT do Django:

- **Model** ([core/models.py](core/models.py)): Define a estrutura dos dados (Project, Task)
- **View** ([core/views.py](core/views.py) e [core/api_views.py](core/api_views.py)): Lógica de negócio e processamento
- **Template** ([core/templates/](core/templates/)): Interface HTML para o usuário

## 📚 Recursos Acadêmicos

Este projeto demonstra:

1. ✅ Criação de modelos Django com relacionamentos
2. ✅ Customização do Django Admin
3. ✅ Implementação de views baseadas em funções
4. ✅ Uso de templates Django com herança
5. ✅ Integração com Bootstrap 5
6. ✅ Criação de API REST com Django REST Framework
7. ✅ Autenticação JWT
8. ✅ Serializers para API
9. ✅ Boas práticas de organização de código

## 🧪 Testando a API

Use ferramentas como:
- **Postman**: Interface gráfica para testar APIs
- **curl**: Linha de comando (exemplos acima)
- **HTTPie**: Alternativa ao curl mais amigável
- **Thunder Client**: Extensão do VS Code

## 📄 Licença

Projeto acadêmico para Trabalho de Conclusão de Pós-Graduação - 2026

---

**Desenvolvido por**: [Seu Nome]  
**Instituição**: PUC Minas  
**Ano**: 2026
