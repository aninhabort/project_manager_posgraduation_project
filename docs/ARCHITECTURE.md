# 📐 Arquitetura e Conceitos do Projeto

Este documento explica os conceitos e arquitetura implementados no Sistema de Gerenciamento de Projetos.

## 🏗️ Padrão MVT (Model-View-Template)

O Django utiliza o padrão arquitetural MVT, uma variação do MVC (Model-View-Controller).

### Model (Modelo) - [core/models.py](../core/models.py)

**Responsabilidade:** Representar a estrutura dos dados e regras de negócio.

```python
# Modelo Project
class Project(models.Model):
    name = models.CharField(max_length=200)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    collaborators = models.ManyToManyField(User)  # Relacionamento N:N
```

**Conceitos aplicados:**
- ✅ **ORM (Object-Relational Mapping):** Abstração do banco de dados
- ✅ **Relacionamentos:** ForeignKey, ManyToManyField
- ✅ **Choices:** Opções pré-definidas (status, prioridade)
- ✅ **Meta class:** Configurações do modelo (ordering, verbose_name)
- ✅ **__str__ method:** Representação legível do objeto

### View (Visão) - [core/views.py](../core/views.py) e [core/api_views.py](../core/api_views.py)

**Responsabilidade:** Processar requisições e retornar respostas.

```python
# View baseada em função (para web)
def home(request):
    projects = Project.objects.all()
    return render(request, 'core/project_list.html', {'projects': projects})

# View baseada em classe (para API)
class ProjectListCreateAPIView(generics.ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
```

**Conceitos aplicados:**
- ✅ **Function-based views:** Views simples como funções
- ✅ **Class-based views:** Views reutilizáveis e genéricas
- ✅ **Generic views:** Views pré-construídas do DRF
- ✅ **QuerySets:** Consultas eficientes ao banco
- ✅ **Prefetch/Select related:** Otimização de queries

### Template (Modelo de apresentação) - [core/templates/](../core/templates/)

**Responsabilidade:** Renderizar HTML para o usuário.

```django
{% extends 'core/base.html' %}

{% block content %}
    {% for project in projects %}
        <h2>{{ project.name }}</h2>
        <p>{{ project.description }}</p>
    {% endfor %}
{% endblock %}
```

**Conceitos aplicados:**
- ✅ **Template inheritance:** Herança de templates (extends)
- ✅ **Template blocks:** Blocos substituíveis
- ✅ **Template tags:** {% for %}, {% if %}, etc.
- ✅ **Template filters:** |date, |truncatewords, etc.
- ✅ **Context variables:** Dados passados da view

## 🔄 Fluxo de Requisição

### Requisição Web (Interface HTML)

```
1. Usuário acessa: http://127.0.0.1:8000/
2. Django router (urls.py) → encontra a rota
3. View (views.py) → processa a lógica
4. Model (models.py) → busca dados no banco
5. Template (*.html) → renderiza HTML
6. Response → HTML é enviado ao browser
```

### Requisição API (REST)

```
1. Cliente faz: GET /api/projects/
2. JWT middleware → valida o token
3. Django router → encontra a rota
4. API View → processa requisição
5. Serializer → converte Model para JSON
6. Response → JSON é retornado
```

## 🗃️ Modelos de Dados

### Relacionamentos

```
User (Django built-in)
  ↓ (ManyToMany)
Project
  ↓ (ForeignKey)
Task
  ↓ (ForeignKey)
User (assigned_to)
```

**Tipos de relacionamentos:**

1. **ManyToMany (N:N):**
   ```python
   # Um projeto pode ter vários colaboradores
   # Um colaborador pode estar em vários projetos
   collaborators = models.ManyToManyField(User)
   ```

2. **ForeignKey (N:1):**
   ```python
   # Uma tarefa pertence a um projeto
   # Um projeto pode ter várias tarefas
   project = models.ForeignKey(Project, on_delete=models.CASCADE)
   ```

3. **on_delete options:**
   - `CASCADE`: Deleta em cascata
   - `SET_NULL`: Define como NULL
   - `PROTECT`: Impede deleção

## 🎨 Django Admin Customizado

### Conceitos Aplicados

```python
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    # Colunas mostradas
    list_display = ('name', 'status', 'start_date')
    
    # Campos de busca
    search_fields = ('name', 'description')
    
    # Filtros laterais
    list_filter = ('status', 'created_at')
    
    # Editar direto na lista
    list_editable = ('status',)
    
    # Interface M2M amigável
    filter_horizontal = ('collaborators',)
```

**Recursos:**
- ✅ Listagem customizada
- ✅ Busca full-text
- ✅ Filtros dinâmicos
- ✅ Edição inline
- ✅ Hierarquia de datas
- ✅ Fieldsets agrupados

## 🚀 API REST (Django REST Framework)

### Serializers

**Conceito:** Convertem modelos Django em JSON e vice-versa.

```python
class ProjectSerializer(serializers.ModelSerializer):
    # Campo calculado
    tasks_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Project
        fields = ['id', 'name', 'status', 'tasks_count']
    
    def get_tasks_count(self, obj):
        return obj.tasks.count()
```

**Funcionalidades:**
- ✅ Validação automática
- ✅ Campos read-only
- ✅ Campos write-only
- ✅ Campos calculados (SerializerMethodField)
- ✅ Serializers aninhados

### Generic Views

**Conceito:** Views pré-construídas para operações CRUD.

```python
# ListCreateAPIView = GET (listar) + POST (criar)
class ProjectListCreateAPIView(generics.ListCreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
```

**Tipos usados:**
- `ListCreateAPIView`: GET + POST
- `RetrieveUpdateDestroyAPIView`: GET + PUT + DELETE

## 🔐 Autenticação JWT

### Conceito

JWT (JSON Web Token) é um token autocontido que carrega informações do usuário.

**Estrutura:**
```
Header.Payload.Signature

eyJ0eXAi...  (Header - tipo e algoritmo)
.eyJzdWIi... (Payload - dados do usuário)
.SflKxwRJ... (Signature - assinatura)
```

**Fluxo:**

```
1. Login → POST /api/token/
   {"username": "joao", "password": "123"}
   
2. Response → Token JWT
   {"access": "eyJ...", "refresh": "eyJ..."}
   
3. Requisições → Header
   Authorization: Bearer eyJ...
   
4. Servidor → Valida token
   - Verifica assinatura
   - Valida expiração
   - Extrai informações do usuário
```

**Vantagens:**
- ✅ Stateless (sem sessão no servidor)
- ✅ Escalável
- ✅ Seguro (assinado)
- ✅ Autocontido (não precisa consultar BD)

### Configuração JWT

```python
# settings.py
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    'ROTATE_REFRESH_TOKENS': True,
}
```

**Tipos de token:**
- **Access Token:** Usado nas requisições (60 min)
- **Refresh Token:** Renova o access token (1 dia)

## 🎯 Otimizações de Query

### Problema N+1

**Problema:**
```python
# ❌ Faz 1 query + N queries (uma para cada projeto)
projects = Project.objects.all()
for project in projects:
    print(project.collaborators.all())  # Query para cada projeto
```

**Solução - select_related (ForeignKey):**
```python
# ✅ Faz apenas 1 query com JOIN
tasks = Task.objects.select_related('project', 'assigned_to')
```

**Solução - prefetch_related (ManyToMany):**
```python
# ✅ Faz 2 queries (otimizado)
projects = Project.objects.prefetch_related('collaborators', 'tasks')
```

## 📁 Estrutura de URLs

### URLs Hierárquicas

```python
# project_manager/urls.py (raiz)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),      # Delega para core
    path('api/token/', TokenObtainPairView.as_view()),
]

# core/urls.py (app)
urlpatterns = [
    path('', views.home, name='home'),
    path('api/projects/', api_views.ProjectListCreateAPIView.as_view()),
]
```

**Conceitos:**
- ✅ URLs modulares (include)
- ✅ Namespaces (app_name = 'core')
- ✅ Named URLs (name='home')
- ✅ Reverse URL resolution

## 🎨 Templates e Bootstrap

### Template Inheritance

```django
<!-- base.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Default{% endblock %}</title>
</head>
<body>
    {% block content %}{% endblock %}
</body>
</html>

<!-- project_list.html -->
{% extends 'core/base.html' %}
{% block title %}Projetos{% endblock %}
{% block content %}
    <h1>Lista de Projetos</h1>
{% endblock %}
```

### Bootstrap Integration

```html
<!-- CDN no base.html -->
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">

<!-- Classes Bootstrap nos templates -->
<div class="card">
    <div class="card-body">
        <button class="btn btn-primary">Botão</button>
    </div>
</div>
```

## 🔒 Permissões e Segurança

### Níveis de Permissão

```python
# API - Requer autenticação
permission_classes = [permissions.IsAuthenticated]

# Endpoint público
permission_classes = [permissions.AllowAny]
```

### CSRF Protection

- **Web forms:** Django adiciona {% csrf_token %}
- **API:** JWT substitui CSRF (stateless)

## 📊 Boas Práticas Aplicadas

### 1. DRY (Don't Repeat Yourself)
- ✅ Template base reutilizável
- ✅ Generic views da API
- ✅ Serializers automáticos

### 2. Separation of Concerns
- ✅ Models = dados
- ✅ Views = lógica
- ✅ Templates = apresentação
- ✅ Serializers = transformação

### 3. Código Limpo
- ✅ Comentários explicativos
- ✅ Nomes descritivos
- ✅ Docstrings em classes/funções
- ✅ Organização em módulos

### 4. Escalabilidade
- ✅ Otimização de queries
- ✅ API stateless (JWT)
- ✅ Código modular

## 🎓 Conceitos para Apresentação

### 1. MVT Pattern
> "O Django utiliza MVT: Models definem os dados, Views processam a lógica, e Templates renderizam o HTML."

### 2. ORM
> "O ORM do Django abstrai SQL, permitindo consultas em Python. Por exemplo: `Project.objects.filter(status='EM_ANDAMENTO')`"

### 3. REST API
> "A API segue princípios REST: recursos identificados por URLs, métodos HTTP semânticos (GET/POST/PUT/DELETE), e formato JSON."

### 4. JWT
> "JWT é um token autocontido que não requer sessão no servidor, tornando a API stateless e escalável."

### 5. Relacionamentos
> "O projeto usa relacionamentos N:1 (Task → Project) e N:N (Project ↔ User), com integridade referencial via ForeignKey."

## 📚 Recursos Avançados Implementados

| Recurso | Implementação | Arquivo |
|---------|---------------|---------|
| Choices | Status e prioridades | models.py |
| Related names | `project.tasks.all()` | models.py |
| Auto timestamps | created_at, updated_at | models.py |
| Admin customization | Filtros, busca, inline | admin.py |
| Prefetch related | Otimização N+1 | views.py |
| SerializerMethodField | Campos calculados | serializers.py |
| Generic views | CRUD automático | api_views.py |
| JWT authentication | Token stateless | settings.py |
| Template inheritance | Reutilização | base.html |
| Bootstrap CDN | Responsividade | templates |

---

**💡 Use este documento como referência para explicar decisões técnicas no seu TCC!**
