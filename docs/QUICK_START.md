# 🚀 Guia Rápido de Inicialização

## ✅ Sistema Pronto para Uso!

O sistema já está configurado e populado com dados de exemplo.

## 🔑 Credenciais de Acesso

### Superusuário (Admin)
- **Username:** `admin`
- **Senha:** `admin123`

### Usuários para Testes de API
- **Username:** `joao.silva` | **Senha:** `senha123`
- **Username:** `maria.santos` | **Senha:** `senha123`
- **Username:** `pedro.oliveira` | **Senha:** `senha123`
- **Username:** `ana.costa` | **Senha:** `senha123`

## 🌐 Acessar o Sistema

### 1. Iniciar Servidor (se não estiver rodando)

```bash
cd /Users/aninhabort/Documents/dev/pucminas/project_manager
source /Users/aninhabort/Documents/dev/pucminas/venv/bin/activate
python manage.py runserver
```

### 2. URLs Disponíveis

| URL | Descrição |
|-----|-----------|
| http://127.0.0.1:8000/ | Página inicial - Lista de projetos |
| http://127.0.0.1:8000/admin/ | Painel administrativo Django |
| http://127.0.0.1:8000/tasks/ | Lista de todas as tarefas |
| http://127.0.0.1:8000/api/ | Status da API REST |
| http://127.0.0.1:8000/api/projects/ | API - Projetos (requer JWT) |

## 🎯 Teste Rápido da Interface Web

1. Acesse: http://127.0.0.1:8000/
2. Você verá 4 projetos cadastrados
3. Clique em "Ver Detalhes" para ver as tarefas de cada projeto
4. Acesse http://127.0.0.1:8000/tasks/ para ver todas as tarefas

## 🔐 Teste Rápido da API

### Passo 1: Obter Token JWT

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "joao.silva", "password": "senha123"}'
```

### Passo 2: Listar Projetos (copie o token do passo 1)

```bash
curl -X GET http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer SEU_TOKEN_AQUI"
```

### Passo 3: Criar Projeto

```bash
curl -X POST http://127.0.0.1:8000/api/projects/ \
  -H "Authorization: Bearer SEU_TOKEN_AQUI" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Meu Projeto via API",
    "description": "Criado pela API REST",
    "status": "PLANEJAMENTO",
    "start_date": "2026-02-01"
  }'
```

## 🔧 Comandos Úteis

### Criar novo superusuário
```bash
python manage.py createsuperuser
```

### Aplicar migrações
```bash
python manage.py makemigrations
python manage.py migrate
```

### Popular banco novamente
```bash
python manage.py shell < populate_db.py
```

### Limpar banco de dados
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
python manage.py shell < populate_db.py
```

## 📊 Dados Cadastrados

### Projetos (4)
1. ✅ Sistema de Vendas Online (Em Andamento)
2. 📋 App Mobile de Delivery (Planejamento)
3. ✅ Sistema de Gestão Escolar (Em Andamento)
4. ✔️ Portal de Notícias (Concluído)

### Tarefas (13)
- 4 tarefas no Sistema de Vendas Online
- 3 tarefas no App Mobile de Delivery
- 4 tarefas no Sistema de Gestão Escolar
- 2 tarefas no Portal de Notícias

### Usuários (4 colaboradores + 1 admin)
- João Silva, Maria Santos, Pedro Oliveira, Ana Costa

## 📚 Arquivos de Documentação

| Arquivo | Descrição |
|---------|-----------|
| [README.md](../README.md) | Documentação completa do projeto |
| [API_GUIDE.md](API_GUIDE.md) | Guia completo de testes da API |
| [QUICK_START.md](QUICK_START.md) | Este arquivo - guia rápido |
| [populate_db.py](../populate_db.py) | Script para popular dados |

## 🎓 Recursos para TCC

### Funcionalidades Implementadas ✅

1. ✅ **Modelos Django** (MVT - Model)
   - Project com relacionamento ManyToMany (User)
   - Task com ForeignKey (Project e User)
   - Choices para status e prioridade

2. ✅ **Views** (MVT - View)
   - Views baseadas em funções para web
   - ViewSets da API REST
   - Autenticação JWT

3. ✅ **Templates** (MVT - Template)
   - Bootstrap 5 via CDN
   - Template base com herança
   - Páginas responsivas

4. ✅ **Django Admin Customizado**
   - list_display
   - search_fields
   - list_filter
   - list_editable
   - filter_horizontal

5. ✅ **API REST**
   - List e Create (GET/POST)
   - Retrieve, Update, Delete (GET/PUT/DELETE)
   - Autenticação JWT
   - Serializers customizados

## 💡 Dicas para Apresentação

1. **Demonstre o padrão MVT:**
   - Mostre os modelos em [core/models.py](../core/models.py)
   - Explique as views em [core/views.py](../core/views.py)
   - Apresente os templates em [core/templates/](../core/templates/)

2. **Admin Customizado:**
   - Acesse /admin/ e mostre os filtros e busca
   - Edite diretamente da lista
   - Mostre o filter_horizontal para colaboradores

3. **API REST com JWT:**
   - Use Postman/Insomnia para demonstrar
   - Mostre o processo de obter token
   - Faça requisições GET/POST em tempo real

4. **Interface Responsiva:**
   - Abra em diferentes tamanhos de tela
   - Mostre os ícones do Bootstrap Icons
   - Navegue entre projetos e tarefas

## 🚨 Solução de Problemas

### Erro: Port already in use
```bash
# Encontre o processo usando a porta 8000
lsof -ti:8000 | xargs kill -9
```

### Erro: Module not found
```bash
pip install -r requirements.txt
```

### Banco corrompido
```bash
rm db.sqlite3
python manage.py migrate
python manage.py shell < populate_db.py
```

## 📞 Estrutura do Projeto

```
project_manager/
├── core/                          # App principal
│   ├── models.py                 # ⭐ Models (MVT)
│   ├── views.py                  # ⭐ Views (MVT)
│   ├── templates/                # ⭐ Templates (MVT)
│   ├── admin.py                  # ⭐ Admin customizado
│   ├── api_views.py              # ⭐ API REST
│   ├── serializers.py            # ⭐ Serializers
│   └── urls.py                   # URLs do app
├── project_manager/
│   ├── settings.py               # ⭐ Configurações
│   └── urls.py                   # URLs principais
├── docs/                          # Documentação
│   ├── QUICK_START.md            # Este arquivo
│   ├── API_GUIDE.md              # Guia da API
│   ├── ARCHITECTURE.md           # Conceitos técnicos
│   └── PROJECT_SUMMARY.md        # Checklist
├── README.md                      # Documentação principal
├── requirements.txt               # Dependências
├── populate_db.py                 # Popular dados
└── manage.py                      # Django CLI
```

---

**✨ Tudo pronto! Boa sorte com seu TCC! 🎓**
